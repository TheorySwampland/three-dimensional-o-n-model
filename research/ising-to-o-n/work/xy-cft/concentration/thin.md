# 任意自适应少量读取的方差幂

**研究推导，待复核。** 在三维自由 XY 的 $\beta_\chi$ 上，采用[稀疏读取](../separated/thin.md)及[二点匹配高斯](../separated/matched-white.md)的标度协变极限，二点为 $\delta_{ab}|x-y|^{-q}$，$0<q=2\Delta<2$，无接触。固定足够小的正剂量 $\tau$ 和一个方向的特殊共形速度。下文把定性 $A_N\to0$ 加强到关于**实际读取比例**的正幂，无需柱曲率。只用[整张配对后的略高于二次积分](../separated/order.md#对同步速度使用)，不要求空间点值一致有界。

令 $n=N^3$，$Y_i$ 为[每格两色标准噪声加 $\tau\Phi(u_i)$](../separated/thin.md#一张表和一个比例)，各 $u_i$ 在本格内有 $L^2$ 范数一。用 $\mu$ 表真实表律，$S$ 为全表的特殊共形得分，$S_{-i}$ 为不读第 $i$ 格时的得分，$L_i=S-S_{-i}$。每个根 $i$ 可先读本格，再按已见数值和独立随机化读取其它格，最终资料记作 $\mathcal A_i$，所读集合记作 $I_i$。若 $|I_i|\le m$，则存在 $C<\infty,\kappa>0$ 使
$$
 \boxed{\qquad
           \sum_{i=1}^n E_\mu |E_\mu[L_i\mid\mathcal A_i]|^2
                               \le C (m/n)^\kappa .
 \qquad}                                                           \tag{1}
$$
也允许在每个根的参考高斯下只知 $\sum_i E_\gamma |I_i|\le nm$。这给出一项新的充分条件：若 $\sum_i E_\mu L_i^2$ 在一列上可由上述左边乘 $o((n/m)^\kappa)$ 上盖，则全场共形。可取 $m/n$ 趋零、允许方差比例也随之趋零。仍待证明所需的相反方向。

## 有限表上的坐标

实坐标用 $a,b$ 编号，各包含格号和一个颜色。令 $H_N$ 是 $2n$ 枚正交窗张成的空间，$C_N$ 为其上压缩的真实二点矩阵，
$$
             J=(1+\tau^2 C_N)^{1/2},\qquad
             Y_a=W(J e_a)
$$
在参考律 $\gamma$ 下成立，$W$ 为 $H_N$ 上的标准高斯，$e_a$ 是窗基。置
$$
        d_a=J^{-1}e_a/\|J^{-1}e_a\|,\qquad p=d\mu/d\gamma .
$$
积掉第 $i$ 格两枚 $W(d_a)$、保留正交补的高斯条件期望记 $Q_i$。同格两方向正交，都与其它格报告正交。不同根的方向无需正交。$\dot p$ 为运动下的密度导数，匹配二点不动，故 $S=\dot p/p$。$p,\dot p,p^{-1}$ 在任一预先固定的高阶范数中一致有界，先取所需阶数再取小 $\tau$，由[匹配密度 (2)](../separated/matched-white.md#参考律和得分)及其负矩估计。

记 $D_v$ 为 $W$ 的方向导数，$D_a=D_{d_a}$，$\widetilde D_a=D_{J e_a}$。$C_N$ 有一致的绝对行和、列和上界。相隔 $l\ge2$ 格的条目至多 $C n^{-1+q/3} l^{-q}$，临近格用局部 Riesz 核行和得 $C n^{-1+q/3}$。因此 $J,J^{-1}$ 的绝对行列和也一致有界，取小 $\tau$ 用幂级数即可，$\|J^{-1}e_a\|$ 一致远离零。此外
$$
             \|W(d_a)-Y_a\|_{L^P(\gamma)}
                              \le C_P n^{-(3-q)/6}                  \tag{2}
$$
对固定 $P$ 成立。因为 $(J-1)^2\le\tau^2 C_N$，$J^{-1}$ 为压缩，用对角元界即可。

## 两个指定导数的位置范数

取 $u>2$ 足够近二，$u<4$，令 $\theta=1-2/u<(3-q)/3$。取任一固定足够高的 $P$，并相应缩小 $\tau$。对 $F=p,\dot p,S$，对 $k=1,2$ 及各槽独立选择的 $\partial_a=D_a$ 或 $\widetilde D_a$，
$$
       \left(\sum_{a_1,\ldots,a_k}
           \|\partial_{a_1}\cdots\partial_{a_k} F\|_{L^P(\gamma)}^u
             \right)^{1/u}
                        \le C_P n^{k(1/u-1/2)} .                     \tag{3}
$$
说明其位置幂。匹配参考下，$p,\dot p$ 的第 $j$ 阶 Hermite 核分别为
$$
       \frac{\tau^j}{j!}(J^{-1})^{\otimes j}
                P_N^{\otimes j} H_j,\quad
       \frac{\tau^j}{j!}(J^{-1})^{\otimes j}
                P_N^{\otimes j}\mathcal K_j H_j ,
$$
$P_N$ 为从空间测试到 $H_N$ 的正交投影，$H_j$ 是真二点排序的磁矩。由[指定边平方估计](../separated/order.md#分摊重边的代价)及其同步导数，两枚原核的空间 $L^u$ 范数至多 $C^j\sqrt{j!}$。

先在 $k$ 枚指定槽上只与相应原窗作内积。每格窗的 $L^{u/(u-1)}$ 范数至多 $n^{1/u-1/2}$，因而先对余槽取 $L^2$ 范数、再对这 $k$ 个格号取 $\ell^u$ 时，代价至多 $C^j\sqrt{j!} n^{k(1/u-1/2)}$。这是逐格 Hölder，再用格内 $L^u$ 质量可加。余槽的正交投影及 $J^{-1}$ 都是二阶压缩，指定槽的矩阵在 $\ell^u$ 上有一致界，由绝对行列和即得。Wiener 等距及超收缩给出的余项因子至多
$$
             \tau^j(P-1)^{(j-k)/2}/\sqrt{(j-k)!}.
$$
因此可对 $j\ge k$ 求和，得 $p,\dot p$ 的 (3)。对 $S$ 用乘积法则及负矩界，两个一阶导数的积用更高固定阶的 (3) 及各指标分别求和即可。特别对 $U_a=pD_a S$ 有
$$
      \sum_a\|U_a\|_8^2\le C,\qquad
      \sum_{a,b}\|\widetilde D_b U_a\|_u^u\le C n^{2-u}.
                                                                        \tag{4}
$$

## 一格的线性余量

有统一估计
$$
       \sum_i E_\mu\left|L_i-\sum_{a\in i}Y_a D_a S\right|^2
                                  \le C n^{-\theta}.                 \tag{5}
$$
确实 $S_{-i}=Q_i(p S)/Q_i p$，从而
$$
       L_i=(1-Q_i)S
           -\frac{Q_i[((1-Q_i)p)((1-Q_i)S)]}{Q_i p}.
$$
记 $b_a=\|D_a p\|_{32}+\|D_a S\|_{32}$，以下无下标范数均取 $\gamma$。由同格高斯 Poincaré、Hölder 和 $Q_i p$ 的负矩，分式的四阶范数至多 $C\sum_{a\in i} b_a^2$，故平方和至多 $C\sum_a b_a^4\le C n^{-2\theta}$，用了 $u<4$。

从 $(1-Q_i)S$ 减去 $\sum_{a\in i} W(d_a) Q_i D_a S$ 后，余量的条件均值为零，两个方向的导数分别为 $(1-Q_i)D_a S$。两次用同格高斯 Poincaré，再把 $Q_iD_a S$ 换为 $D_a S$，四阶误差至多 $C\sum_{a,b\in i}\|D_b D_a S\|_8$。其平方和至多
$$
           C n^{1-2/u}\left(\sum_{a,b}\|D_b D_a S\|_8^u\right)^{2/u}
                            \le C n^{-\theta}.
$$
最后换 $W(d_a)$ 为 $Y_a$，由 (2) 和 (3) 的一阶平方和，代价至多 $C n^{-(3-q)/3}$。以 $p$ 的二阶范数回到 $\mu$ 证明 (5)。

## 查询一条真实路径

对 $\gamma$ 下中心化的任意高斯 Sobolev 变量 $U$ 和一条自适应查询路径，设最终资料为 $\mathcal A$，$\Pi_I$ 为已读方向 $J e_b$ 的张成空间投影。则
$$
     E_\gamma|E_\gamma[U\mid\mathcal A]|^2
            \le E_\gamma\|\Pi_I\nabla_W U\|^2
            \le E_\gamma\sum_{b\in I}|\widetilde D_b U|^2 .        \tag{6}
$$
初始可先给出全部私有随机化。每次查询前，下一枚方向已由历史选定，正交补上的高斯仍标准。将当前的两枚方向投影到未见空间并正交化，对揭露后条件均值的增量用这两个坐标的高斯 Poincaré，再按未见的其余坐标用条件 Jensen。于是该步方差至多是真实梯度在这两个新增方向投影的期望平方。各步只依赖过去的选择保证这一步合法，沿实际路径新增子空间又彼此正交。加总得第一式。第二式用每一份已见 Gram 矩阵均至少为单位阵。初始 $U$ 本身只依赖表，不依赖私有随机化。

$U_a$ 在同时反号下为奇，均值为零。以 $i(a)$ 表对应格。由 (4)、(6) 及对下标和样本共同使用 Hölder，
$$
 \begin{aligned}
        D&=\sum_a E_\gamma
                  |E_\gamma[U_a\mid\mathcal A_{i(a)}]|^2\\
         &\le E_\gamma\sum_{a,b}\mathbf1_{\{b\in I_{i(a)}\}}
                                             |\widetilde D_b U_a|^2
             \le C (nm)^\theta (n^{2-u})^{2/u}
             = C (m/n)^\theta .
 \end{aligned}
$$
不同根分别自适应也成立。因根的回答已知，换回真实条件均值，
$$
 \begin{aligned}
 \sum_a E_\mu\left|E_\mu[Y_a D_a S\mid\mathcal A_{i(a)}]\right|^2
     &=\sum_a E_\gamma
          \frac{Y_a^2|E_\gamma[U_a\mid\mathcal A_{i(a)}]|^2}
               {E_\gamma[p\mid\mathcal A_{i(a)}]}\\
     &\le C\sum_a \|E_\gamma[U_a\mid\mathcal A_{i(a)}]\|_4^2
      \le C D^{1/3}.
 \end{aligned}
$$
这里用负矩的条件 Jensen，再在二阶与八阶之间插值并用 (4)。结合 (5) 给 (1)，例如 $\kappa=\theta/3$。如只在真实律控制期望读取数，$E_\mu p^{-2}<\infty$ 和 $|I_i|\le n$ 使参考律平均读取比例至多为真实比例的常数倍平方根，故仍有正幂。

最后[匹配高斯极限式 (1)](../separated/matched-white.md)给 $\lim_N\sum_i E_\mu L_i^2=0$ 当且仅当共形，得到开头的充分条件。估计允许每格先按[固定表原格卷积](../separated/thin.md#回到原格)取得上述量，再送 $N\to\infty$，没有声称格距和 $N$ 同时变化时仍有相同幂次。
