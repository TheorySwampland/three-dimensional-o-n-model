# 两种偏转方向给出低场区的绝对响应界

**研究推导，待复核。** 沿用[少量位置加场](mask.md)的普通自由盒、固定根、中心异常、$S,w_*,M,p(w),R=L^{3/2-\sigma}$ 和 $e,e'$。这里取 $N\ge5$，在原来 $A,Y,Z$ 外另选正交单位轴 $T$。目标是[两轴极值检验](../centerstep/cap.md)中横向响应**逐项取绝对值**后仍小，同时把改变的场只放在稀疏点上。

固定 $\lambda>0$，写 $G=\lambda A+Y$。选 $\varepsilon>0$ 足够小，满足
$$
       4\varepsilon<1,\qquad
       4\varepsilon(3/2-\sigma)<\sigma,\qquad
       e'+2\varepsilon(3/2-\sigma)<7/90 .
$$
置 $\kappa=R^{-\varepsilon}$，$\tau=R^{1-\varepsilon}$。对 $B\subset S$ 和各点的号 $\zeta_j=\pm1$，只在 $S$ 施加指数场
$$
          H_j=w\left[A+ R\mathbf1_{\{j\in B\}}
                                   (\zeta_jY+\kappa T)\right].
$$
每点有三种选择。$A$ 分量在整个 $S$ 上相同，$Z$ 一直为空轴。

## 结论

记实场图上的
$$
 \begin{gathered}
       a=\langle A_x\rangle,\qquad y=\langle Y_x\rangle,\qquad
       z=\langle T_x\rangle,\qquad b=\lambda a+y,\qquad t=b/a,\\
       n_j=w\langle Z_xZ_j\rangle/a,\qquad
       (-c_j,q_j,l_j)=\frac w a
              \operatorname{Cov}(G\cdot s_x,(A_j,Y_j,T_j)).
 \end{gathered}
$$
给定 $S$ 上任一概率 $\nu$。在 $L^{-3}\le w\le w_*$ 内有一组 $dw/w$ 长度至少 $c\log L$ 的场强，每个场强都能选择上述 $B,\zeta$ 使
$$
 \boxed{\begin{aligned}
     &L^{-e'}\le b\le C L^{-e},\qquad
           \lambda\le t\le C,\qquad w\,\partial_w b\le-\delta b,\\
     &\sum_{j\in S}|q_j|\le C R^{-\varepsilon},\qquad
                        \sum_{j\in S\setminus B}c_j\ge\delta t/2,\\
     &c/R\le n(B)\le C R^{-1+3\varepsilon}\log L,\qquad
                 \max_j n_j\le L^{-3/2+e'+o(1)},\\
     &\frac{|B|}{|S|}+\nu(B)
             +\frac1{\log L}\sup_{L^{-3}\le u\le w_*}p(u)(B)
                                   \le C R^{-1+\varepsilon}.
 \end{aligned}}                                                     \tag{1}
$$
这里 $\delta>0$，求导时保持选择不变。常数允许依赖固定参数。$n$ 是当前真实图上的概率。于是未偏转的位置中至少有 $L^{3/2-e'-o(1)}$ 处给正的 $c_j$，且总的 $|q_j|$ 比这批点的 $c_j$ 之和小一个严格幂。$q_j$ 的测试在根是 $G$，在供给点是 $Y$，未声称 $Y,Y$ 的全部协方差都小。

## 限制被选点的实际响应

取[参考响应包络](mask.md#参考响应沿场强的总变化)的概率 $\omega$，特别是 $p_j(w)\le C\log L\,\omega_j$。用
$$
        D(B)=\prod_{j\in B}(1+\tau\omega_j),\qquad
              F(w)=\max_{B,\zeta} b(w,B,\zeta)/D(B).
$$
空集给 $F(w)\ge\lambda M(w)$。反射全部 $Y$ 号得每个极大表有 $y\ge0$，所以 $t\ge\lambda$。共同转动给
$$
     \sum_j n_j=1,\qquad y/a=R\sum_{j\in B}\zeta_j n_j,
                            \qquad z/a=\kappa R n(B).
$$
对 $B\ne\varnothing$，用[半圆比较 (5)](../../../ising-to-o-n/work/ising-ii/semicircle.md#两个不同背景的点态比较)，基面取 $A,Y$，升高方向取 $T$。尽管 $Y$ 扰动有正有负，$T$ 分量在改动处均严格正。得到
$$
      (a-M(w))^2+y^2+z^2
            \le z\,\frac{1+\kappa^2}{\kappa}R M(w)p(w)(B).
$$
未改动的位置按连续性处理。故 $z\le C\kappa^{-1}R M(w)p(w)(B)$，$b\le C_\lambda M(w)[1+\kappa^{-1}R p(w)(B)]$。由 $D(B)\ge1+\tau\omega(B)$ 得
$$
      \lambda M(w)\le F(w)\le C R^{2\varepsilon}\log L\,M(w).
                                                                    \tag{2}
$$
在极大表上还有 $a\ge \lambda M(w)D(B)/t$，与 $z$ 的上界合并得
$$
       n(B)=\frac{z}{a\kappa R}
              \le C t\,\frac{\log L}{\kappa^2\tau}
              = C t R^{-1+3\varepsilon}\log L.                      \tag{3}
$$
空集也满足 (2)、(3)。这是把有限翻转的余项按被选点先加总所需的估计。

## 两个方向的有限翻转

由[协方差算子界](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，$(c_j^2+q_j^2+l_j^2)^{1/2}\le |G|n_j$。增添或取消一个偏转时，$b$ 的一阶公式分别给 $aR(\zeta_jq_j+\kappa l_j)$ 及其负值，余项绝对值至多 $C a R\eta n_j$，其中 $\eta=wR$。这是[单点二阶导数 (4)](mask.md#极大表与平均选择)在方向 $\zeta_jY+\kappa T$ 上的同一证明，作插值的仿射因子沿此方向归一后使用，仍保留 $Z$。

在未选点分别试两种偏转，在已选点试取消。由极大性，
$$
 \begin{aligned}
    |q_j|+\kappa l_j
       &\le (t/R)\tau\omega_j+C\eta n_j &&(j\notin B),\\
    \zeta_j q_j+\kappa l_j
       &\ge (t/R)\frac{\tau\omega_j}{1+\tau\omega_j}
                              -C\eta n_j &&(j\in B).
 \end{aligned}                                                       \tag{4}
$$
置 $P=R\sum_{j\in B}(\zeta_j q_j+\kappa l_j)$。在所有极大表上，
$$
       P\ge t\sum_{j\in B}\frac{\tau\omega_j}{1+\tau\omega_j}
                                  -o(t).
$$
事实上总余项由 (3) 至多 $Ct\eta R^{3\varepsilon}\log L=o(t)$，用到 $\eta\le L^{-\sigma+o(1)}$。同一张表上将所有场共同放大，或在 $A,Y$ 平面共同转动，分别得到
$$
       w\,\partial_w b=a(P-\sum_j c_j),\qquad
          1-\lambda y/a=\sum_j q_j+ R\sum_{j\in B}\zeta_j c_j .     \tag{5}
$$
由 $t\ge\lambda$ 及 $P\ge-o(t)$，$F$ 的对数斜率在可导点有固定下界。

## 选取同一组场强

由[起终点估计](mask.md#在同一份极大表上逐点翻转)及 (2)，$\log F$ 从峰值位置 $w_p$ 到 $w_*$，截在 $-e'\log L,-e\log L$ 间有 $(e'-e)\log L$ 的净下降。于是与所引证明一样，有对数长度至少 $c\log L$ 的场强同时满足
$$
            L^{-e'}\le F(w)\le L^{-e},\qquad
                        w\,\partial_w F\le-\delta F
$$
且 $F$ 可导。任一极大表都给同一对数斜率。由 (5)，
$$
                \delta t+P\le\sum_j c_j\le |G| .
$$
故 $t\le C$，$a\ge c L^{-e'}$，$n_j\le w/a$ 给 (1) 的最大点权。由 $R\max_j n_j=o(1)$，(4) 第二行使所有已选点都满足 $\tau\omega_j=o(1)$，再由 $P$ 的下界得 $\tau\omega(B)\le C$，从而 $D(B)\le e^C$。这证明了 (1) 的第一、四行。

最后在 $S\setminus B$ 加总 (4) 第一行，在 $B$ 上只用 (3)，得
$$
             \sum |q_j|\le C(\kappa+\tau/R+\eta+n(B))
                                          \le C R^{-\varepsilon}.
$$
同理 $\sum_{j\notin B}c_j\ge\delta t-o(t)-|G|n(B)\ge\delta t/2$。由 (5) 第二式和 $y/a\le Rn(B)$ 有
$1\le o(1)+(\lambda+|G|)R n(B)$。这给出 (1) 剩下的下界。整个论证只在三种离散选择间作比较，没有假定极大表在新增方向的二阶变分上仍是极大。
