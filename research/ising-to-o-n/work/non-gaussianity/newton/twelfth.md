# 初图算子界与三分之二的调号次数

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。令
$$
 z=s^1+\mathrm i s^2,\quad
 a_r=r^{-3}\sum_{i\in Q_r}\langle z_0\bar z_i\rangle,\quad
 b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\quad
 x=\limsup_r\log_r(r^3a_r),\quad p=\limsup_r\log_r(r^3b_r).
$$
设 $\mathcal O$ 为[真迹上的初图算子界 (8)](separate.md#初始算子越过原端点)，允许任给多项式留盒尺度、任给负幂例外以及任给小正幂的二范数上界。那么
$$
        \boxed{\qquad \mathcal O\quad\Longrightarrow\quad
                              p>1.12 .\qquad}                       \tag{1}
$$
不用 Wick。这里的 $1.12$ 对应[循环字上的打包 (1)](../returnpath/packing.md)对 $2m$ 枚编号给出至多 $2m/3+O(1)$ 个冲突。

## 两项普通磁幂

设有 $\mathcal O$ 且 $p\le1.12$，置
$$
        e=0.12,\quad\beta=2-e=1.88,\quad\lambda=1.5418,\qquad
           B_r=\max_{1\le l\le r}(l/r)^3 b_l,\quad
           \theta_r=B_r/a_r .
$$
由[打包后的磁幂与权比 (3)](../returnpath/packing.md)及下面的计算，
$$
            p\le1.12<x<3-\lambda,\qquad
              \theta_r\lesssim r^{-\delta}
                      \quad(0<\delta\le10^{-6}\ \text{为某个常数}).   \tag{2}
$$

只需证 $3-x>\lambda$。假设 $\lambda_*=3-x\le\lambda$。按[真边树中的两次角比较](tenth.md#普通磁幂)先用 $\mathcal O$ 得
$\lambda_*\ge7/4-2e=1.51$。无内边表用该文 (2)，其中 $3-2\beta<0$；另有
$$
\begin{gathered}
   (11+2e-5\beta)/3<2,\qquad 3+\lambda_*-3\beta<0,\\
   13/4-19\beta/12>0,\qquad 10/3-5\beta/3>0,\\
   3-\lambda_*-5\beta/6<0,\quad
   3-\lambda_*-\beta<0,\quad 6-\lambda_*-5\beta/2<0 .
\end{gathered}
$$
取 $s=(\beta-\lambda_*)/2,\ \kappa=15-27/\beta$，则
$6+\lambda_*-4\beta-s\lambda_*/6<-0.021$。所以[长腿插值的参数式 (8)](explicit.md#有初图算子界时的参数式)仍适用，给出
$$
\begin{split}
 0\le{}&(1-\kappa)\left[3-\frac{31}{12}\beta+\frac54\lambda_*
                     +s\left(3-\frac53\beta-\frac{\lambda_*}{6}\right)\right]\\
       &+\kappa\left[3-\frac83\beta+\frac43\lambda_*
                     +s\left(3-\frac{14}{9}\beta-\frac{2\lambda_*}{9}\right)\right].
\end{split}
$$
右侧对 $\lambda_*$ 递增，在 $1.5418$ 处小于 $-0.00010$，矛盾。

## 两组门槛

沿用[两次选择的推导 (4)–(6)](before.md#设有初图算子界)。取 $\rho=1/5,\ \zeta=\delta/100$，对数以所选尺度 $R$ 为底。记 $\Phi$ 为磁权 $a_r$ 的负对数插值，
$$
 g(u)=\Phi(u)-u,\qquad h(u)=\max_{0\le v\le u}(\beta v-\Phi(v)).
$$
给定初图振幅独立读两条普通桥，沿后一条桥在前一条整迹上的接触列取出端距对数 $\ell_i\ge t$ 的全部 $m$ 条游程。各枚所选端点到最近其它所选端点的距离对数上截至 $t$，记为 $s_v$。仍有 $8\beta/5>3$ 及 $3-4\beta/3<1$，故[位移](../returnpath/slab.md)和[条数](../returnpath/finite.md)都适用，见[仅按二荷计费](../returnpath/slow.md#逐处只用二荷的分离代价)。固定距离档与次序合计位置后，联合质量的负对数至少为
$$
          \sum_i [A(\ell_i)+\zeta\ell_i]
                   -\tfrac12\sum_v B(s_v,t)
                        -3(1/\omega-1)mt-C_0-o(1).                 \tag{3}
$$
$\omega<1$ 是位移指数，$C_0$ 不随门槛和条数而变。第一组 $A,B$ 直接取[保留近点增益的 (5)](before.md#第一组保留近点增益)。

第二组仍在真边上把辅助步半径上截到 $R^t$。连接段两端用同一字母，首末没有连接腿的两枚编号用单独字母。由循环字的冲突界，插值后总调号代价至多
$\rho et(2m/3+O(1))\le(2\rho e/3)\sum_i\ell_i+O(1)$。
又按[严格权比分离的用法](../returnpath/margin.md#普通磁幂和两种费用)，每份多荷费至少为 $\max\{h(s_v),\delta s_v\}$，故可将每个端点的 $2.2h$ 改为 $2.1h+0.1\delta s_v$。这给 (3) 的第二组
$$
           A(u)=(2-\rho)\Phi(u)-(3+2\rho e/3+\zeta)u,\qquad
           B(s,t)=(3-0.2\delta)s-(1+2\rho)\Phi(s)-4.2h(s).
$$

写 $A\ge dg-Ch$，$B$ 去掉近点增益后至多为 $bg-ch$。两组系数依次为
$$
\begin{array}{c|c|c|c|c}
         & b &c&C&d\\ \hline
 1&(1+e-2\rho+4\rho e)/(1-e)&3+\rho-b&
              (1+\rho e+\zeta)/(1-e)&2-C\\
 2&(1+e-4\rho+2\rho e-0.2\delta)/(1-e)&2.8-b&
              (1+\rho+2\rho e/3+\zeta)/(1-e)&2-\rho-C .
\end{array}
$$
令 $k_1=(\beta-\lambda)/(\lambda-1),\ k_2=0.2$，各行取 $a=d-Ck$，
$D_\xi=4(c-\xi)ak-(b-\xi k)^2$。代入上值有

| 组 | $\xi$ | $a$ 下界 | $D_\xi$ 下界 | $cd-bC$ 下界 | $b(b-d)/(cd-bC)$ 上界 |
| --- | --- | --- | --- | --- | --- |
| 第一组 | $0.38$ | $0.110$ | $0.043$ | $0.821$ | $0.103$ |
| 第二组 | $0$ | $0.141$ | $0.095$ | $0.418$ | $0$ |

第一组 $b\ge\xi,\ c\ge3\xi,\ 1-\rho\ge2\xi,\ C>d,\ bC/d<b/k_2$。第二组
$$
                          d-b=\frac{0.19\delta}{1-e}>0 .
$$
故可照[门槛递推](before.md#门槛选择及结论)先在 $h\le k_1 g$ 的全区间选第一组，若不可用就在内部 $h\le k_2 g$ 的子区间选第二组。取 $3(1/\omega-1)<\zeta/2$，由 (3) 在所选门槛给出游程长度对数和的上界。第二组在子区间外的游程只用条数控制，上界可依赖已经固定的子区间右端。由 (2) 中的 $x>p$ 和 $2\lambda>3$，[同根两桥](tenth.md#同根两桥)的求和与正底矛盾，得到 (1)。
