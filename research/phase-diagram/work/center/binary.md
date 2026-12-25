# 切边的二值辅助自旋在任意外角下都有指数衰减

研究推导，待复核。取三维最近邻 XY，$0<\beta\le\beta_c$，$\pi$ 为全格自由态，$\eta$ 为任意 Gibbs 态。沿用[反号后的穿边配分比](flip.md)
$$
           P_\eta(A)=\eta(e^{-H_A}),\qquad
           H_A=\beta\sum_{i\in A,j\notin A:i\sim j} C_{ij}.
$$
任取有限 $\Lambda$。给 $A\subset\Lambda$ 概率正比于 $P_\eta(A)$，以 $\sigma_i=1-2\mathbf1_{\{i\in A\}}$ 记这套自旋，外部全为正号。其律记为 $\lambda_\eta^\Lambda$。以下估计控制这套辅助自旋，**没有**给出真实自旋的指数衰减。

## 磁化的两端

对任意 $i\in\Lambda$，取 $r=d_1(i,\Lambda^c)$。存在绝对 $c>0,C<\infty$ 使
$$
  \boxed{\qquad
         0\le\lambda_\eta^\Lambda(\sigma_i)
            \le\lambda_\pi^\Lambda(\sigma_i)\le Ce^{-cr}.
       \qquad}                                                       \tag{1}
$$
事实上 $\lambda_\eta^\Lambda$ 下任意符号乘积的期望都非负。由[反号酉表示](flip.md#整组酉算子)，有 $P_\eta(A)=\langle1,U_A1\rangle$，任一字符 $\chi$ 的加权和都是
$$
        \sum_{A\subset\Lambda}\chi(A)P_\eta(A)
         = 2^{-|\Lambda|}
             \left\|\sum_{A\subset\Lambda} \chi(A) U_A1\right\|^2\ge0 .
$$
另一方面，$\lambda_\eta^\Lambda$ 对 $\lambda_\pi^\Lambda$ 的密度正比于 $L_\eta(A)$，随 $A$ 不减。后者参考概率有 FKG 格条件，由[两侧自由配分](flip.md#求和及保留参考核)。因此有 (1) 前两步比较。

## 点态的收缩

引入联合律
$$
     d\mathbb Q_\eta^\Lambda(\theta,A)
                    \ \propto\ e^{-H_A(\theta)}\,d\eta(\theta)
$$
其中 $A$ 取计数。给定 $\theta$，二值自旋在内点的 Ising 键强为
$$
                 K_{ij}=\frac\beta2 C_{ij}
$$
允许正负，外部符号全正。给定 $\sigma$ 及 $\theta_{\Lambda^c}$ 后，内部是只保留同号端点相接的 XY 图，真实外角可任意指定。

给定全部 $\theta$，由[有符号 Ising 的自避路上界](../../../ising-to-o-n/work/ising-ii/prism/replica.md#自避路必要条件)，
$$
     |\mathbb Q_\eta^\Lambda(\sigma_i\mid\theta)|
        \le C\sum_{\gamma:i\to\Lambda^c}
                           \prod_{xy\in\gamma}\frac\beta2 |C_{xy}|,
$$
沿不重顶点、首次出界的路求和。现对一条 $l$ 步路，只在它的内部 $l-1$ 个点中选出较多的二分色。给定 $\sigma$ 及这些点以外的全部角，被选点在角律下独立，每处合场模 $H$ 不超过 $6\beta$。若前后两个邻点的角为 $b,d$，则
$$
   \mathbb E|\cos(\theta-b)\cos(\theta-d)|
                       \le \tfrac12(1+I_2(H)/I_0(H)) .
$$
这是 Cauchy 及二次余弦矩。每个所选点支付两条不重合的路边，其余边用一。于是
$$
      \mathbb E_{\mathbb Q_\eta^\Lambda}\prod_{xy\in\gamma}|C_{xy}|
                             \le a^{(l-1)/2},
   \qquad
       a=\sup_{0\le H\le6\beta}\tfrac12(1+I_2(H)/I_0(H)).
$$
仍有 $5\beta\sqrt a/2<1$，这里用[两星的温度上界](../erosion/twin.md)中 $\beta_c<0.470$。给出有理数核算，令 $v=(H/2)^2\le(141/100)^2$。由
$$
   I_0(H)=\sum_{k\ge0}\frac{v^k}{(k!)^2},\qquad
   I_2(H)=\sum_{k\ge1}\frac{v^k}{(k!)^2}\frac{k}{k+1},
$$
二者之比随 $v$ 不减，因逐项比不减。在最大 $v$ 处前七项直接相加，再用 $v<2$ 及后续项的相邻比不超过 $1/32$，有 $I_2/I_0<11/25$。因此 $a<18/25$，且 $(5\cdot0.470/2)^2(18/25)<1$。长度 $l$ 的路至多 $6\cdot5^{l-1}$ 条，逐项求和给出
$$
              \mathbb E_{\mathbb Q_\eta^\Lambda}
                      |\mathbb Q_\eta^\Lambda(\sigma_i\mid\theta)|
                                \le C e^{-cr} .
$$
这个证明本身不要求 $\eta$ 的外角有共同方向。上式还容许乘上只读全部真实角且模至多一的测试。在 $i$ 与外界之间只让 $\sigma$ 的**其余**内点取任意给定值时不能沿用这一步。

## 整张辅助表及余下的配分增量

因有随机序，可将 $\lambda_\eta^\Lambda,\lambda_\pi^\Lambda$ 耦合为第一份的集合包含第二份。在 $D\subset\Lambda$ 上总变差因而至多
$$
              C\sum_{i\in D} e^{-c d_1(i,\Lambda^c)} .
$$
还可在相同耦合中保留[删点比的增量](flip.md#求和及保留参考核)。取 $U=\Lambda$ 及 $w\equiv1$，令 $A$ 先按参考分布，$L=L_\eta$，则
$$
 \boxed{\qquad
   \frac{\mathbb E_{\lambda_\pi^\Lambda}[L(A\cup\{i\})-L(A)]}
        {\mathbb E_{\lambda_\pi^\Lambda} L(A)}
                            \le C_\beta e^{-cr}.
       \qquad}                                                       \tag{2}
$$
具体地，减去两份选中概率，得到 $\operatorname{Cov}_{\lambda_\pi^\Lambda}(L,\mathbf1_{\{i\in A\}})/\mathbb E L$。在 $i$ 以外的集合上取条件协方差，所余两条件均值的协方差非负，因格条件使两者不减。单点条件选中率 $b$ 在一处加入该点只改至多六条边，因而 $b,1-b$ 都有一致正下界。故条件协方差 $b(1-b)[L(A\cup\{i\})-L(A\setminus\{i\})]$ 的平均至少给分子乘固定常数，结合 (1) 得 (2)。

这里使用了形状不定的整个 $A$。若它稠密，加入 $i$ 的实际删点增量可比在原图上小很多，目前不能将 (2) 直接用于 $A=\varnothing$。
