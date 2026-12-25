# 用条件零点和零场磁化率检验极点余迹

**研究推导，待复核。** 在[单层实验](posterior.md#单层实验)的 $N=3,4$、平方尾、$\eta=d^{1/4}\to0$ 的对角列上，给出对数似然的两侧概率界。它把可能影响压力主项的振幅信息定位到条件角图的零点上。判据只需针对一列趋向无穷的固定场强逐个验证。下文还给出只涉及零场条件磁化率的充分条件。未证明临界球面图满足这些条件。

## 一次检验覆盖较弱场

用该文的 $I,J,k,r,M$，记 $\pi_x$ 为单层加场 $\sqrt x\,M^1/\eta$ 后表 $r$ 的边缘，$x\ge0$，场方向在 $J$ 内。写 $\lambda_x=d\pi_x/d\pi_0=\ell_{\sqrt x}$。令
$$
     b=\log(1/\eta),\qquad
     C_R(x)=\int(\lambda_x-e^b)_+\,d\pi_0 .
$$
下面用的一般门槛是 $a e^b$，其中 $a>0$ 固定。**每个此类门槛下的超额积分均随 $x$ 递增**（指不减）。

事实上给定全图两块平方振幅，$J$ 块为带振幅的 Ising 或 XY。它的磁矩母函数随各 $r_i$ 递增。对 $y>x$，$\lambda_y/\lambda_x$ 也递增。对场强积分对数配分的一阶导数即可，因为带场的加权磁化随每个振幅递增。对 Ising 用 Griffiths，对 XY 把正场接到同一幽灵点，用整体旋转后与幽灵点的点积及 Ginibre。条件场强及普通边强均随本块振幅递增。加了幽灵点后，振幅格条件仍成立，见[正场下两块比较](../../../dimer-hit/vector.md#扰动的四点和正场输入)。所以 $\pi_y$ 随机支配 $\pi_x$。对任意 $H>0$，
$$
 \int(\lambda_x-H)_+\,d\pi_0
     = \sup_E(\pi_x(E)-H\pi_0(E))
     = \pi_x(\lambda_x>H)-H\pi_0(\lambda_x>H).
$$
最优事件递增，换成 $\pi_y$ 再取上确界即得结论。

因此若对某个 $x_0>0$ 有 $\eta\lambda_{x_0}\to0$ 于 $\pi_{x_0}$ 概率，就对每个 $0<x<x_0$ 也成立，甚至可对该区间一致取概率上界。确实
$$
  \pi_x(\eta\lambda_x>2a)
      \le 2\int(\lambda_x-a/\eta)_+\,d\pi_0
      \le 2\pi_{x_0}(\eta\lambda_{x_0}>a).
                                                                   \tag{1}
$$
由[局部排除 (8)](posterior.md#在指定的场强区间排除额外质量)，这时额外质量 $\rho$ 只能落在最小 $k$ 个特征值之和至少为 $x_0$ 的矩阵上。为处理零的端点，若某个投影的迹为零而全迹为正，小幅转动即可使其落在 $(0,x_0)$。零矩阵本身没有额外质量。特别，以下各项充分条件只要沿某个 $x_j\uparrow\infty$ 对每个固定 $j$ 成立即得精确压力主项。

## 条件角图的谱

先只用有限图上一个非负磁窗的单层实验。给定振幅 $r$ 后，定义
$$
 p_r(x)=\log\mathbb E_0[e^{\sqrt x M^1/\eta}\mid r],\qquad
 p(x)=\log\mathbb E_0 e^{\sqrt x M^1/\eta}.
$$
这里自变量是缩放后的场强**平方**。给定 $r$ 的 $J$ 块只余一轴或一平面。用 Ising 或 XY 的单轴 Lee–Yang 乘积（[谱权单位 (8)](../../../dimer-hit/transport.md#补偿线性源)）写
$$
 p_r(x)=\sum_j\log(1+u_j),\qquad u_j=\frac{x w_j(r)}{2\eta^2},
 \quad \sum_j w_j(r)=V_r,\quad \sum_j w_j(r)^2=d_r ,
$$
其中 $V_r=\mathbb E_0[(M^1)^2\mid r]$，$d_r=V_r^2-\mathbb E_0[(M^1)^4\mid r]/3$。两个量都在**零场条件角图**上求。$p$ 也有相同乘积，由[单轴零点](../../../continuity/cone-source.md#实铁磁图)，谱权和为 $1$，平方和为 $\eta^4$。所有乘积先在有限图使用。

定义
$$
 \begin{split}
 A_r(x)&=p_r(x)-x p'_r(x)
       =\sum_j\left(\log(1+u_j)-\frac{u_j}{1+u_j}\right),\\
 K_r(x)&=-x^2p_r''(x)=\sum_j\left(\frac{u_j}{1+u_j}\right)^2 .
 \end{split}
$$
去下标表示未条件化的量。由积分 $\int_0^u t(1+t)^{-2}\,dt$，
$$
     0\le K_r/2\le A_r\le \frac{x^2 d_r}{8\eta^4},
            \qquad 0\le A(x)\le x^2/8.                            \tag{2}
$$
$A_r$ 对很大的 $u_j$ 只按对数收费。尤其它不等于把条件第四亏损除以单层第四亏损。

## 对数似然的自适应误差

对 $0<\delta\le1/2,\ z>0$，在 $\pi_x$ 下有
$$
 \boxed{\quad
  |\log\lambda_x-A_r(x)+A(x)|
       \le 2\delta K_r(x)+z/\delta
     \quad\text{除去概率至多 }2e^{-z}.
 \quad}                                                           \tag{3}
$$
这项估计不需要条件磁化方差的先验界。确实，对 $y=x(1\pm\delta)$ 都有 $\mathbb E_{\pi_x}[\lambda_y/\lambda_x]=1$。因此除外事件上两次对数增量都不超过 $z$。在两点之间 $-x^2p_r''\le4K_r(x)$，又 $p$ 凹，故
$$
 \log\lambda_y-\log\lambda_x
  \ge \pm\delta x(p'_r(x)-p'(x))-2\delta^2 K_r(x).
$$
用两个符号即得 (3)。取期望时还有无误差公式
$$
 \mathbb E_{\pi_x}\log\lambda_x
       =\mathbb E_{\pi_x}A_r(x)-A(x),\qquad
 \operatorname{Var}_{\pi_x}(xp'_r(x))
       =\mathbb E_{\pi_x}K_r(x)-K(x).
$$
这是对 $\int\exp p_r(x)\,d\pi_0=\exp p(x)$ 求一次及两次导数。

对固定 $x>0$，令 $\delta=b^{-1/2}$，得
$$
         \frac{\log\lambda_x-A_r(x)}{b+A_r(x)}
                        =O_{\pi_x}(b^{-1/2}).                    \tag{4}
$$
特别地，下列任一项足以在 (1) 使用 $x_0=x$。

1. $(b-A_r(x))/\sqrt b\to+\infty$ 于 $\pi_x$ 概率。只需在 $A_r\le b$ 的事件上用 (3)、(2)。
2. 对某个常数 $\epsilon>0$，在 $\pi_x$ 概率趋于一的事件上有 $d_r\le (8-\epsilon)\eta^4 b/x^2$。这由 (2) 化到第一种。
3. 对某个常数 $\epsilon>0$，在 $\pi_x$ 概率趋于一的事件上有
   $$
                   V_r\le1+(4-\epsilon)\eta^2 b/x .              \tag{5}
   $$
   为证此条，令 $B_r=xV_r/(2\eta^2)-p_r(x)$，$B=x/(2\eta^2)-p(x)$。逐项有 $u-\log(1+u)\ge\log(1+u)-u/(1+u)$，故 $B_r\ge A_r$，且 $B\le x^2/8$。于是
   $$
      \frac{x(V_r-1)}{2\eta^2}
                =\log\lambda_x+B_r-B\ge \log\lambda_x+A_r-x^2/8 .
   $$
   在 $\eta\lambda_x>a$ 上 $\log\lambda_x\ge b+\log a$，由 (3) 得 $A_r\ge b-O_{a,x,z}(\sqrt b)$，仍只舍去概率 $2e^{-z}$。这与 (5) 矛盾。先取极限再令 $z\to\infty$。

这些常数是充分界，未证明必要性。反方向，若在某个固定门槛 $\eta\lambda_x>a$ 上概率保持正底，则在仍有正底的质量上，$A_r$、$d_r$、$V_r-1$ 必须同时至少达到 $b-O(\sqrt b)$、$(8\eta^4/x^2)(b-O(\sqrt b))$ 和 $(4\eta^2/x)(b-O(\sqrt b))$。常数可依赖概率正底。

## 只在零场取样

对 $x>0$，在 $\pi_0$ 下记
$$
           H_R(x)=\log\mathbb E_{\pi_0}
                   \exp\left\{\frac{x}{2\eta^2}(V_r-1)\right\}.
$$
则对任一 $y>x$，只要
$$
          \limsup_R H_R(y)/b < 2(y/x-1),                          \tag{6}
$$
就能在 (1) 使用 $x_0=x$。确实 $\lambda_x\le\exp\{x(V_r-1)/(2\eta^2)+x^2/8\}$，所以 (5) 失败的概率至多为
$$
       \exp\{x^2/8+H_R(y)-(2-\epsilon/2)(y/x-1)b\}.
$$
由 (6) 可选足够小的 $\epsilon>0$。整条证明没有用 $V_r$ 在有场条件角图上的协方差来替代它的零场值。

例如若
$$
             \liminf_{y\to\infty}
                   \frac1y\limsup_R \frac{H_R(y)}{b}=0 ,
$$
则精确压力成立。事实上 $H_R(y)/y$ 随 $y$ 不减，所以这个条件也就是对每个固定 $y>0$ 有 $H_R(y)=o(b)$。目前尚不能从无条件二阶矩推出这种尾界，尤其 $\mathbb E_{\pi_0}V_r=1$ 和 $\mathbb E_{\pi_0}d_r=\eta^4+\operatorname{Var}_{\pi_0}V_r$ 仍允许稀有的大值。

## 保留辅助场积分还能放宽似然门槛

在[局部排除 (8)](posterior.md#在指定的场强区间排除额外质量)中，若只需覆盖开集 $O\subset(0,\infty)$，可把其单层条件替换为几乎处处 $t\in O$、$x=t^2$ 时
$$
        \boxed{\qquad
        \frac{\eta\lambda_x(r)}{(1+K_r(x))^{1/4}}
                       \longrightarrow0\quad\text{于 }\pi_x\text{ 概率}.
        \qquad}                                                     \tag{7}
$$
此时不必另假设 (1) 的右边趋零。这里利用两份振幅表对应**同一个**待积分场强，故在零点谱给出大曲率时可以容许更大的似然。上文从较大场强传到较小场强的单调性只对未加分母的检验使用。

只须重证[单层实验 (7)](posterior.md#单层实验排除投影块的稀有振幅)中从 $\mathbb P$ 到 $\mathbb Q_J^0$ 的一步。设表事件 $E_R$ 满足 $(\pi_0\otimes\pi_0)(E_R)\le C\eta^2$。对该文的紧集取围住它的有限个闭区间，位于 $O$ 内且并集的内部包含紧集。区间外辅助场仍用磁化集中和可积控制函数处理。区间内换成 $x=t^2$，径向积分权在每段 $[a,A]\subset (0,\infty)$ 一致有界。于是只需证明
$$
       \int_a^A (\pi_x\otimes\pi_x)(E_R)\,dx\longrightarrow0 .
$$
给定 $\epsilon>0$，依 (7) 和控制收敛，可丢掉两份表中至少一份的 (7) 左边大于 $\epsilon$ 的部分，损失趋零。所余积分换回零场，对固定 $r,r'$ 写
$$
      f(x)=p_r(x)+p_{r'}(x)-x/\eta^2,\qquad
      k_*=K_r(A)+K_{r'}(A).
$$
有 $-f''(x)\ge k_*/A^2$。在所保留的集合 $E(r,r')\subset[a,A]$ 上，
$$
      e^{f(x)}\le\lambda_x(r)\lambda_x(r')
       =e^{f(x)+2B(x)}
       \le\epsilon^2\eta^{-2}\sqrt{1+k_*},
$$
其中 $0\le B(x)\le A^2/8$，用到 $K_r$ 随 $x$ 不减。

若 $k_*\ge1$，对任意可测集 $E\subset[a,A]$ 有
$$
        \int_E e^{f(x)}\,dx\le
             C_A k_*^{-1/2}\sup_{x\in E}e^{f(x)} .
$$
确实，在最大点右边从该侧 $E$ 的下确界起积分，此处右导数非正，函数至少按 $k_*/(2A^2)$ 乘距离平方下降。左边从上确界同理，空侧省略。最大点在端点时只需一侧。若 $k_*<1$，直接用区间长度。故在 $E(r,r')$ 上的似然乘积积分至多为 $C_A'\epsilon^2\eta^{-2}$，再对零场两表的事件 $E_R$ 积分只剩 $O(\epsilon^2)$。送 $\epsilon\downarrow0$ 即证 (7) 足够。

例如，若对几乎处处固定 $t$，$\eta\lambda_x$ 在 $\pi_x$ 下紧，并且对每个 $c>0$ 和每个有限 $L$ 有
$\pi_x\{\eta\lambda_x>c,\ K_r(x)\le L\}\to0$，仍可排除该区间。后一小曲率情形值得单独看。由 (3)，在 $K_r\le L$ 的事件上 $\log\lambda_x-A_r$ 的绝对值超出常数的联合概率可随该常数增大而一致趋零。如果同时 $\eta\lambda_x>c$，就需要 $A_r\ge b-O_{\Pr}(1)$。而 $u_j\le1$ 的项对 $A_r$ 的贡献总和至多 $2L$，$u_j>1$ 的项数至多 $4L$。因此这类例外必须靠有界多个很大的条件谱权与 $\eta^2$ 之比来产生。尚未得到其所需的概率控制。
