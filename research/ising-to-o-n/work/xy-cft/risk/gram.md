# 同剂量下的整格后验双抽样

[独立 Poisson 比较](poisson.md)对任意先验给出固定倍数的剂量夹逼。三维最近邻自由 XY 在 $\beta_\chi$ 假设有非零全格距磁极限时，能匹配**相同剂量**，控制报告后两次独立抽样的整个真自旋联合律。以下为研究推导，待复核。

## 结论

取 $a=1/L$，$b=b(a)$，$c_a=b^2L^3$。区域 $H$ 为固定有界立方壳或长方体，按格心取点。记 $\mu$ 为全格自由态，给定报告 $Z$ 后独立抽两份完整原格配置，令
$$
                Q_Z=\mathbb E\big[\mu(\cdot\mid Z)
                                      \otimes\mu(\cdot\mid Z)\big].
$$
取 $t>0$ 固定，$0<\alpha<1$ 固定。在 $H$ 上比较两种通道。

* $G$ 在各点给出独立标准高斯加 $\sqrt\lambda s_i$，$\lambda=t/c_a$。
* $P$ 在各点独立抽 $\operatorname{Pois}(p)$ 枚[一谐波字母](poisson.md)，$p=2\lambda/\alpha^2$。每次独立均匀选坐标，再读均值为 $\alpha s_i^k$ 的一个符号。

则
$$
                \boxed{\quad\|Q_G-Q_P\|_{\rm TV}\longrightarrow0.\quad} \tag{1}
$$
因而[有号屏蔽](../pressure/kernel.md)中的 $\Lambda_G(A,B)$ 可直接换为 $\Lambda_P(A,B)$，误差对任意两端统一，甚至两端都可含报告点。没有断言给定真配置后两种报告互相模拟。

令 $M$ 为 $P$ 中所有位置、次数和坐标的表，不含符号回答。对任意实 Hilbert 空间值函数 $F$，$\|F\|\le1$，记
$$
  R_G(F)=\mathbb E\|F-\mathbb E(F\mid G)\|^2,\qquad
  R_{P,M}(F)=\mathbb E\big[\|F-\mathbb E(F\mid P)\|^2\mid M\big].
$$
还有
$$
      \boxed{\quad\sup_{\|F\|\le1}
           \mathbb E_M|R_{P,M}(F)-R_G(F)|\longrightarrow0 .\quad}       \tag{2}
$$
这里先选函数再取掩膜平均，函数可以依赖格距。特别是对任意另一记录 $A$，若 $K$ 为 $A,H$ 真联合律相对边缘乘积的密度，可取 $F(H)=\sqrt{K(\cdot,H)}$，因它在 $L^2(\mu_A)$ 中的范数逐 $H$ 为一。故 (2) 给出[单端平方根风险](poisson.md#在临界-xy-中的一侧预测)的随机掩膜版本。式 (1) 本身只比较已经平均掩膜的概率。

根据[全列的严格指数](../endpoint/strict.md)，$1/2<\Delta<3/4$，故 $|H|p^2=o(1)$，这里 $|H|$ 指格点数。可将 $P$ 改为每点独立以概率 $1-e^{-p}$ 读取一次，去掉所有重复读数，不影响两式。期望使用 $O_t(L^{2\Delta+o(1)})$ 枚回答。

## 完全相同的似然 Gram 核

参考律 $\nu$ 分别取纯高斯和同样次数、坐标配独立公平回答的 Poisson 律。令 $L_x(z)$ 为给定格点配置 $x$ 的报告似然，允许在公式中把点信号 $s_i(x)$ 改成任意 $|v_i(x)|\le1$。高斯的似然保留二次正规化项。对两组信号 $v,w$，两种参考各自都有
$$
  \int L_v(z)L_w(z)\,d\nu(z)
                       =\exp\left(\lambda\sum_{i\in H}v_i\cdot w_i\right).
                                                                    \tag{3}
$$
高斯直接积分。单枚公平字母 $e\in\{\pm e_1,\pm e_2\}$ 的似然为 $1+\alpha e\cdot v_i$，两个似然的乘积均值为 $1+\alpha^2 v_i\cdot w_i/2$，再用 Poisson 母函数即得。

令 $U=(s_i/\sqrt{c_a})_{i\in H}$，即磁场的正交格胞坐标。将 $H$ 按固定有限长方块划分，每块正体积，按格心分配，记块均值正交投影为 $\Pi$。用 $\bar s=\Pi s$ 替代真实信号，以横杠表示相应的似然和报告。定义
$$
         K_t(x,x')=e^{t\langle U(x),U(x')\rangle},\qquad
         K_t^\Pi(x,x')=e^{t\langle\Pi U(x),\Pi U(x')\rangle}.
$$
$L,\bar L$ 两者的交叉 Gram 核也正是 $K_t^\Pi$。因此
$$
 \int(L_x-\bar L_x)(L_{x'}-\bar L_{x'})\,d\nu
                              =K_t(x,x')-K_t^\Pi(x,x').              \tag{4}
$$

按格距极限后再使块网格趋细，有
$$
     \|K_t\|_{L^2(\mu^2)}+\|K_t^\Pi\|_{L^2(\mu^2)}\le C_t,\qquad
     \delta:=\|K_t-K_t^\Pi\|_{L^2(\mu^2)}\longrightarrow0 .             \tag{5}
$$
事实上，对任意 $q>0$，两核的 $q$ 次矩按指数展开分别为
$$
          \sum_{n\ge0}\frac{(qt)^n}{n!}
                  \big\|\mathbb E(\Pi U)^{\otimes n}\big\|^2
$$
及取 $\Pi=I$ 的同一式。由[全阶磁张量 (1)](../arm/moment.md#全阶与报告)一致收敛。对数之差的平方范数除以 $t^2$ 是 $(I-\Pi)\mathbb E[U\otimes U](I-\Pi)$ 的 Hilbert–Schmidt 范数平方。它在所述极限下趋零，因[二点局部平方收敛](../endpoint/strict.md)且分块条件平均强趋于恒等。每个固定网格上，格心指示函数按格胞延拓后在 $L^2$ 趋于相应块指示函数，足以处理取整。取 $q>2$ 去掉指数尾得到 (5)。

## 压缩在后验双抽样中的代价

记 $T:L^2(\mu)\to L^2(\nu)$ 的核为 $L_x(z)$，另记 $p=T1$，本节的 $p$ 表报告密度。固定格距下这些算子都是 Hilbert–Schmidt。由 (3)、(4)，
$$
     \|T\|_{S_4}+\|\bar T\|_{S_4}\le C_t,\qquad
     \|T-\bar T\|_{S_4}=\delta^{1/2},\qquad
     \|p-\bar p\|_2\le\delta^{1/2}.
$$
这里 $\|T\|_{S_4}^2=\|T^*T\|_{S_2}$。双抽样相对 $\mu^2$ 的密度为
$$
           \int L_x(z)L_{x'}(z)\,\frac{d\nu(z)}{p(z)} .
$$
把分母换成 $p\vee h$，$0<h<1$，在 $L^1(\mu^2)$ 的误差至多为 $h$，因对两份配置积分后只在 $p<h$ 损失至多 $p$。保持该分母，分子两个似然分别换成 $\bar L$，所得算子核的二范数误差至多为 $C_t\delta^{1/2}/h$，由
$\|T_1^* M T_2\|_{S_2}\le\|T_1\|_{S_4}\|M\|\|T_2\|_{S_4}$，其中 $M$ 为倒数乘子。再把分母换为 $\bar p\vee h$，一范数误差至多
$$
      \int \bar p^2\left|\frac1{p\vee h}-\frac1{\bar p\vee h}\right|d\nu
          \le h^{-1}\|\bar p\|_2\|p-\bar p\|_2 .
$$
撤去最后的截断。故对两类报告，块压缩的总变差代价都至多 $C_t(h+\delta^{1/2}/h)$。

对于 (2)，预测平方的被积函数为 $\|TF(z)\|^2/p(z)$。在 $\|v\|\le s$ 上，$\|v\|^2/s$ 是 $2\langle v,w\rangle-s\|w\|^2$ 对 $\|w\|\le1$ 的上确界，故是 Lipschitz 的。$T-\bar T$ 的算子范数至多 $\delta^{1/2}$，对 Hilbert 值函数同样成立。由 Cauchy，两类报告各自压缩的风险代价至多 $3\delta^{1/2}$。Poisson 情形可先将绝对值移进按 $M$ 给定后的参考积分，所以这里也控制 (2) 所需的绝对误差平均。

## 固定分块上的同一耦合

每块 $B$ 有 $n_B$ 个格点。取
$$
        u_B=\sqrt{\lambda n_B}\,\bar s_B,\qquad
        m_B=2\lambda n_B/\alpha^2 .
$$
固定块表，$m_B\to\infty$，$u_B$ 在 $\mu$ 下紧，后者由磁窗二阶界。压缩高斯实验在参考下的对数似然是
$$
                   \sum_B(u_B\cdot Z_B-|u_B|^2/2)
$$
其中 $Z_B$ 独立标准高斯。压缩 Poisson 实验在参考下，若块内全部字母为 $e_j$，令
$$
          W_B=\sqrt{2/m_B}\sum_{j\in B}e_j,\qquad
          S_B=(2/m_B)\sum_{j\in B}e_j e_j^*.
$$
$S_B\to I$ 于概率。在给定 $M$ 后，每个坐标的和为独立公平符号和，次数除以 $m_B$ 依概率趋于 $1/2$。用各坐标的分位数耦合，可使 $Z_B$ 仍独立于 $M$ 而 $W_B-Z_B\to0$ 于概率。得到和以后按条件均匀分配各符号，保持原参考律。多余高斯方向独立补齐。

在这个共同参考上，Poisson 对数似然为
$$
   \sum_B\sum_{j\in B}\log(1+\sqrt{2/m_B}\,e_j\cdot u_B)
      =\sum_B\left(u_B\cdot W_B-\tfrac12 u_B^* S_B u_B\right)
                                                 +o_{\Pr}(1).
$$
可先限制 $u_B$ 有界，逐项 Taylor 余量之和为 $O_{\Pr}(m_B^{-1/2})$，再用紧性撤去。两种压缩似然之差于 $\mu$ 乘共同参考下依概率趋零。由 (3)，各自的平方积分等于 $\mathbb E\exp(\sum_B |u_B|^2)$，按[磁窗矩 (3)](../arm/power.md#结果)对每个固定块表一致有界。故两者在一范数趋同。

若两个似然在共同参考上的一范数平均差为 $\epsilon'$，它们的报告边缘一范数差至多为 $\epsilon'$，按一边真实报告律积分的后验一范数差至多 $2\epsilon'$。独立抽两份只使后者至多翻倍。故压缩双抽样在总变差中趋同。对单位球值 $F$ 用同一 Lipschitz 比较，保留 $M$ 的条件化，给 (2) 的固定分块结论。合并两次压缩并让块网格趋细，得到 (1)、(2)。去掉重复读数只需在同一实验中忽略第二枚以后的回答，两个实验可视为以 $o(1)$ 概率不同的记录，同样的条件核估计即可。
