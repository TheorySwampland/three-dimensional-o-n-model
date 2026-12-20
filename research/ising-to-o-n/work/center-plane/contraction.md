# 以真实的外邻层比较任意中间分解

考虑[有向分解](../center-kernel/directed.md)中的正转移 $T$。这里把每次半步变分中的中间读数退回到真实的另一层，得到两个不含分解的界和一个半柱对数比检验。仍假设两个端权相同。记
$$
 C_K(p,q)=\tfrac12[D(p\Vert\sigma)+D(q\Vert\sigma)]+\Phi_K(p,q)
                    +\log\|K\|,\qquad V_K(q)=C_K(q,q),
$$
其中 $K=T,T^2$，$\|T\|=\lambda$，$\Phi_K$ 见[原层变分](../center-kernel/action.md)。半步核另按[半步定义](../center-kernel/directed.md#一半步及其两种自耦合)，常数是 $\tfrac12\log\lambda$。下文的 $a_j,R_j,\Delta_j,V_j$ 均为原转移的量，$a_j=C_T(p_{j-1},p_j)$。

## 保留一侧

从真实路径取相邻两层 $X,Y$，边缘为 $p,q$，联合密度写成
$$
          a(x)T(x,y)b(y)/Z,\qquad
                 p(x)=a(x)(Tb)(x)/Z .
$$
这里同一字母也用作相对于单层先验 $\sigma$ 的密度。令
$$
     f(x)=\log(a(x)/\sqrt{p(x)}).
$$
给 $T$ 任意正分解 $AB^*$，中间变量 $H$ 按分解权在抽完 $X,Y$ 后补入。记 $\rho$ 为其分布，$k_h$ 为 $X$ 给定 $H=h$ 的分布。对新的任意概率 $\nu$，有
$$
 \boxed{\begin{aligned}
 C_A(\nu,\rho)-C_A(p,\rho)
    &=\inf_{\int r_h d\rho=\nu}\int D(r_h\Vert k_h)\,d\rho(h)
               -\tfrac12D(\nu\Vert p)+(\nu-p)f\\
    &\ge C_T(\nu,q)-C_T(p,q).
 \end{aligned}}                                                       \tag{1}
$$
只须对有限熵 $\nu$ 使用。以下各式先取紧空间严格正连续核，在[高斯因子](../center-kernel/product.md)的情形也成立，因所用的中间边缘为有界平移的高斯混合，交叉项至多线性增长。

确实，$(X,H)$ 密度是 $a(x)A(x,h)(B^*b)(h)/Z$，它是给定边缘的极小耦合。把任何替换律 $\rho(dh)r_h(dx)$ 相对它的熵展开，$h$ 上的读数相消，减去半个 $X$ 边缘熵增量即得第一行。对 $(X,Y)$ 则把 $A,\rho$ 换成 $T,q$，第一行的末两项完全不变。按原来的 $Y\mid H$ 将 $r_H$ 平均到给定 $Y$。由于原分解下 $X,Y$ 在给定 $H$ 后独立，原来 $k_H$ 的相应平均正是 $X\mid Y$。相对熵的共同凸性给第二行。全程没有要求分解核相同。

由此对单个半步的非负差得到
$$
 0\le g_A=C_A(p,\rho)-\inf_\nu C_A(\nu,\rho)
             \le g_{X|Y}:=C_T(p,q)-\tfrac12 V_{T^2}(q).                \tag{2}
$$
这里 $2\inf_\nu C_T(\nu,q)=V_{T^2}(q)$，由在两份 $q$ 间补入一个实层得出。把 $X,Y$ 换序得另一半步。若 $X,Y$ 依次为距中心 $j-1,j$ 的两层且 $j\ge2$，
$$
         g_{X|Y}\le a_j-R_j,\qquad
         g_{Y|X}\le a_j-R_{j-1}=\Delta_j .
$$
事实上对任意 $1\le i\le L$，把两个 $p_i$ 之间的真实 $2i$ 步全部换成 $i$ 次 $T^2$ 的自耦合，给出 $2R_i\le V_{T^2}(p_i)$。这里对于这两个实层差分别估计，并未用它们替换[同一分解两半步差之和](../center-kernel/directed.md#二退回同一个中间边缘)的上界。

## 只看半柱对数比

记 $\mathcal J(F\mid Y)=\mathbb E[\log\mathbb E(e^F\mid Y)]-\mathbb E F$。由 (1) 的等式版，
$$
 \begin{aligned}
 g_{X|Y}
   &=\sup_h\left\{\mathbb E\log\mathbb E[e^{h(X)-f(X)}\mid Y]
            +p f-\tfrac12\log p(e^{2h})\right\}\\
   &\ge\mathcal J(-f(X)\mid Y)\ge0 .                                  \tag{3}
 \end{aligned}
$$
事实上对 $X$ 新边缘的半个相对熵用有界测试 $2h$ 作变分，再对每个 $Y$ 取指数倾斜。下界取 $h=0$。允许给 $f$ 加任意常数。

取 $u_k=T^k b_{\rm end}$，距中心 $i$ 的一层 $X_i$，令
$$
                  F_i=\tfrac12\log(u_{L+i}/u_{L-i}).
$$
对着外邻层 $X_{i+1}$，有 $f=F_i+\mathrm{const}$，对着内邻层 $X_{i-1}$ 则变号。设 $2\le i<L$，以 $\mathcal H_i$ 表示给定内外两邻层，得到
$$
 \boxed{\quad
    \mathbb E\log\left\{
       \mathbb E(e^{F_i(X_i)}\mid\mathcal H_i)
       \mathbb E(e^{-F_i(X_i)}\mid\mathcal H_i)\right\}
                       \le a_i-R_i+\Delta_{i+1} .
 \quad}                                                               \tag{4}
$$
这只用多给一层条件会减小 $\mathcal J$。左侧的条件律恰是两面确定场下的真实单层 Gibbs 律。各样本中，对 $F_i$ 作指数倾斜 $t F_i$，条件对数配分的二阶导数为倾斜方差。因此左侧也等于该方差关于 $(1-|t|)dt$ 在 $[-1,1]$ 上积分后再作外平均。它测的是在真实两邻层背景下改变左、右半柱相对权重所付的代价。

## 少用一个实层

取连续四层 $U,X,Y,W$，距中心依次为 $j-2,j-1,j,j+1$，$2\le j<L$。在第一、第三条边任选两份分解，照[有向分解](../center-kernel/directed.md)记 $B=B_{j-1},A=A_{j+1}$，中间边缘分别为 $\rho,\zeta$。此处 $B,A$ 分别连接 $X,Y$。以 $g_B,g_A$ 表示 (2) 中相应的单侧差，则
$$
 \boxed{\begin{aligned}
  S_{BA}(\rho,\zeta)-g_B-g_A
     &\ge C_{T^2}(p_{j-2},p_{j+1})-a_{j-1}-a_{j+1}\\
     &\ge a_j-V_0 .
 \end{aligned}}                                                       \tag{5}
$$
对两侧同时以 $(1)$ 换成同一份 $\nu$，把两式相加后取下确界。左侧是共享新实层与保留原两层的半步代价差。右侧共享新实层即为 $T^2$ 的代价，得到首行。再将原来三步换为这两步，在中心补一个原转移的停留，得第二行。

特别设 $S_{T^2}$ 为 $T^2$ 的配平差。令
$$
              d_i=a_i-\tfrac12 V_{T^2}(p_{i-1}),\qquad
              e_i=a_i-\tfrac12 V_{T^2}(p_i).
$$
则 (5) 中间量是 $S_{T^2}(p_{j-2},p_{j+1})-d_{j-1}-e_{j+1}$。另一方面
$$
 \begin{aligned}
  S_{T^2}(p_{j-2},p_j)&=d_{j-1}+e_j,\\
  S_{T^2}(p_{j-1},p_{j+1})&=d_j+e_{j+1}.
 \end{aligned}
$$
这是两种不同奇偶起点的真实两步。因而[异常所需的对数分离](../center-kernel/alternate.md#三一个对所有分解都适用的判据)已经迫使**同一个两步核**对相隔三层的代价远高于对这两次相隔两层的代价。该核有[单层混合给出的导数界](layer.md#跨过一个真实层)。还需要控制跨奇偶的额外代价，仅有 (4) 给出的同层倾斜方差尚未推出这个控制。
