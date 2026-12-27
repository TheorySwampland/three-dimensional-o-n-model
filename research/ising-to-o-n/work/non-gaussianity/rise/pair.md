# 两条外腿保留实际质量的逐点磁多项式

**研究推导，待复核。** 用[有效图上的整张三次表](../flux/triple.md#输入和结论)的三维最近邻、零场、$N=3,4$、偶周期磁化率端点、原温度周期热力学极限及 W。$s$ 是 $3/2<\rho<2$ 的宽二荷纪录，要求该页的严格向外幂，$q$ 是旧路后的有效图。本页不用真三荷。令 $g=g_s,\ b=b_s,\ c=b/g,\ \alpha=1/\sqrt2$。取有效测量区内部的固定盒 $D$，在格点位置 $j$ 写 $S_j=z_j/\sqrt g$，位置测度 $d\ell=s^{-3}d\#$，$S_f=\int f S\,d\ell$。记 $F$ 为 $D$ 的指标，以下有别于[合计时间矩](tandem.md#两个单位)只在于格点腿的单位已放入 $S$。

两根非负普通外腿 $U,P$ 任意，$V_q(U,F)=\langle z_U\bar S_F\rangle_q$，给 $U$ 调整到 $V_q(U,F)=1$，不规定 $P$ 的单位。用
$$
   M=\tfrac12\langle z_U z_P\bar S_F^2\rangle_q>0,\quad
   Q_s(i,j)=\frac{\langle z_U z_P\bar S_i\bar S_j\rangle_q}{2M},
     \qquad m_s(i)=Q_s(i,F).
$$
此处 $m_s(i)$ 只表示两臂同窗的对称终点密度。$Q_s$ 在每槽按 $d\ell$ 积分，$Q_s(F,F)=1$。特别容许 $M/V_q(P,F)\to0$。

先有
$$
       0\le Q_s(i,j)\le2m_s(i)m_s(j).                              \tag{1}
$$
确实固定两根正腿，保留负源，最低齐次项是 $Q_s$ 乘正常数，实稳定。故关于 $Q_s$ 与 $F$ 正交的空间上 $Q_s$ 非正。由 $m_s\otimes m_s-Q_s$ 半正定及对角元不超过 $m_s(i)^2$ 得 (1)。

## 只用一根通常单位的弱端

令 $h_s(i)=\langle z_U\bar S_i\rangle_q$，$h_s\to h$ 一次强收敛，$h>0$ 几乎处处。与所引三次表换归一时可用一枚覆盖 $D$ 的较大光滑窗，按[弱端换胞](../frame/adjacent.md#结论)及[一访正底](../flux/visit.md#一访的正底)调整常数。给一列 $j/s\to x\in D^\circ$，假设 $h_s(j)\to h(x)=a>0$ 及所引三次表的一访系数趋于 $2a$。再设
$$
        m_s(j)\lesssim1,\qquad
              \lambda_s(j)=\frac{\langle z_U z_P\bar z_j^2\rangle_q}
                                  {\alpha b M}\longrightarrow0 .   \tag{2}
$$
在与 $x$ 保持正法向间隙的有限个内盒上做测量，任取子网使 $h_s,m_s$ 同时有界。按[远胞报告](../flux/remote.md#一根真磁腿和一根弱腿)取实稳定坐标，写
$$
    V=-\mathrm i z_U,\quad Z=-\mathrm i z_P/M,\quad
    B=-\mathrm i\bar S_j,\qquad H=B^2/(\alpha c).
$$
以 $P_L$ 表插入词 $L$ 后按原图磁核作 Wick 排序的指数平均，磁源 $(-u,v)$ 作用于 $(-\mathrm i\bar S,-\mathrm i S)$，按 $d\ell$ 积分。写
$$
       X=\int h_s u\,d\ell,\quad Y=-\int K(j,i)v(i)\,d\ell(i),
       \qquad Q=Q_s(u,u),\qquad R=Q_s(j,u)
$$
（$K$ 是原格图在 $g$ 单位的核）。两行有分槽的有界右逆，可在给定网以外的两座内盒上先补一份有此性质的网。确实 $h_s$ 一次强收敛到正函数，$m_s$ 在 $D$ 上积分一，截掉充分高的值仍可保留固定正体积。则
$$
 \boxed{\qquad
       P_{VZ}=Q+o(1),\quad
       P_{VZB}=QY-2R+o(1),\quad
       P_{VZH}=QY^2-4RY+o(1).
       \qquad}                                                      \tag{3}
$$
误差指在任意有限批、两个槽二阶范数有界的方向上，逐个固定次数的一致小量。已知分母表为
$$
        P_V=X,\quad P_{VB}=XY-a,\quad
                     P_{VH}=XY^2-2aY                                \tag{4}
$$
加相同意义的误差，后两表还满足[实根测试](../harmonic/roottest.md#设定)的整张 Hilbert–Schmidt 收敛和阶乘界，见[三次表](../flux/triple.md#输入和结论)及[带普通真点的输入](../flux/remote.md#一根真磁腿和一根弱腿)。这种用法只需给 $U$ 的普通行截断。$Z$ 另带的倒数不进入 (4)。

## 真实相对单位下的方向上界

对 (3) 各式，先控制零到二、三、四阶方向导数。可把两槽测试都用同一非负二阶单位窗 $r$ 盖住，容许固定倍数。$P_{VZ}$ 只需 (1)。$P_{VZB}$ 保留两根弱腿作[共同抽取](../../xy-cft/endpoint/exchange.md#同号的两根远腿)，与它们同表的两枚反号腿取自 $j$ 及若干 $r$，用 (1)，其余配法只用普通磁核。具体用
$$
        V_q(S_j,S_r)\lesssim1,\qquad V_q(S_r,S_r)\lesssim1,
$$
分别由法向间隙、[磁行的二阶误差](../frame/array.md#在移动的空带后同时恢复每根普通磁行的平方和)及原图行和得到。

含 $H$ 时，需要对 $l=1,2$ 控制
$$
        \frac{\langle z_U z_P\bar z_j^2
                                    |S_r|^{2l}\rangle_q}{Mb} .
$$
按[冻结一根弱腿和一枚真点](../frame/direct.md#一枚格点上的统一界)，与 $z_U\bar z_j$ 交换 $z_P$。置
$$
       L_l=\langle z_U\bar S_j\,|S_r|^{2l}\rangle_q,\qquad
       C_l=\langle z_U S_r\bar z_j^2\,|S_r|^{2(l-1)}\rangle_q/b .
$$
上式乘 $h_s(j)$ 后至多为
$$
         C_l'\big(\lambda_s(j)L_l+Q_s(j,r) C_l\big).
$$
$L_l$ 用普通配对，$C_l$ 先把两枚真点腿的伙伴一同抽出。只需
$$
      \frac{\langle z_U S_r\bar z_j^2\rangle_q}b+
      \frac{\langle S_r^2\bar z_j^2\rangle_q}b \lesssim1 ,
$$
这两项正是[一枚真二荷的方向输入](../frame/intercept.md#只用两个测量行)。它们不使用 $m_s(j)$ 的正底。由 (2) 及 $h_s(j)$ 的正底，上界成立。加回 Wick 收缩只付有界算子。

## 最低次数为零时的符号

用[相邻商次数](../harmonic/roottest.md#沿短步的次数与界)，在 (4) 的每一表上添 $Z$，正的伸缩量可依格距变化。于是对应极限次数至多为二、三、四。以下只在有限个有界方向、各自的分槽投影和辅助方向上取系数聚点。第一式只有二次项 $Q$。令 $T=P_{VZB}$，$W=P_{VZH}$，均指极限。读实稳定的 Rayleigh，
$$
           (XY-a)Q\ge X T,\qquad
            T(XY^2-2aY)\ge(XY-a)W .
$$
分别在 $V,VB$ 的背景上对 $B,Z$ 使用，第二式约掉 $H$ 的正乘数。第一次的最高齐次差在第二槽换号时反号，故 $[T]_3=QY$。一次项是 $-2R$。第二次的六次差同理，$[W]_4=QY^2$，这里 $[W]_4$ 因总荷约束在两槽分别二次，$[T]_3$ 分别二次和一次。$W$ 的常数项由 (2) 为零，二次项 $J$ 在两槽分别线性。把第二槽乘 $t$，第二个不等式两边之差在 $t=0$ 为零，故一次项
$$
                            4aRY+aJ=0 .
$$
这就是 (3)。此处没有在两份单臂归一后再将渐近误差除以 $M$。
