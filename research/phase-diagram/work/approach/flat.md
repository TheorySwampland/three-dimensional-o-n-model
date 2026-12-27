# 有序点趋向零磁化时，零被动场易面能量的统一范围

研究推导，待复核。三、四分量，$\kappa$ 在正紧段，$h\downarrow0$，记各向同性正场的 $m=M_\kappa(h)\to0$、$b_0=A_\kappa(h)=u^4$ 及 $A_*=A_\kappa(0+)$。用 $q=\gamma-\kappa\ge0$，$a_i=X_i^2+Y_i^2,\ T=P_0\cdot P_{e_1}$。$E_{q,h}$ 在被动 $Z$ 方向加场 $h$，$E^t_q$ 则只在活动 $X$ 方向加场 $t$。本页不使用[任意弱易面有序假设](gate.md)。

若某个 $d>135/7$ 满足
$$
                h=o(m u^{d-1}),\qquad q=o(m u^{d-2}),              \tag{1}
$$
则 $m_*(\kappa)>0$ 最终成立。令 $\nu_X$ 是该温度定向 $+X$ 的各向同性纯态。在任一固定参数先取偶周期极限，则只要 $q>0$，
$$
   \boxed{\qquad
       E_{q,0} a_0=2/N+\frac{N-2}{N}A_*+o(b_0),\qquad
       E_{q,0} T=\nu_X T+o(b_0).
              \qquad}                                             \tag{2}
$$
这里允许任意聚点，不要求易面图的唯一性。包括有被动场的结果为
$$
 \boxed{\quad
    0\le E_{q,h} a_0-E_{0,h} a_0\le b_0+o(b_0),\qquad
    0\le E_{q,h} T-E_{0,h} T\le C b_0 .
          \quad}                                                  \tag{3}
$$
特别[场路熵](entropy.md) $d_{\rm ent}\le C q b_0$，无须假设活动磁化率或零频原子有界。

## 在另一根方向放一枚较大的场

取 $t=m u^{d-1}$。由[相对二荷](plateau.md)有
$$
         m_*(\kappa)\ge u^2/4,\quad A_*\sim b_0,\quad
                       A_\kappa(t)\sim b_0,\quad M_\kappa(t)\le 2u .
$$
因 $q u/t\to0$，在有限周期从 $\kappa$ 增加活动强度到 $\kappa+q$，全程有
$$
          M=E^t X_0\le 3 M_\kappa(t),\qquad
               S=M/t\le S_+=6u/t
$$
对各给定参数的充分大周期成立，见[活动场倒数比较 (2)](../stream/displace.md#只在途中加活动场)。这里起点是否有零场磁化不影响正场微分式。

取 $A=E^t(X_0^2-Y_0^2)$。在此路径上有更细的协方差式
$$
    |\partial_\gamma A|+|\partial_\gamma E^t a_0|
             \le C\left[S A+\sqrt S+S^2/V\right].                  \tag{4}
$$
确实由[交叉负号](split.md#交叉的负号)及同一分块下两份 $XX$、两份 $YY$ 的协方差非负，左边至多固定倍的
$$
           \sum_{ij\text{ 普通键}}
         \operatorname{Cov}\big(X_0^2-Y_0^2,\ X_iX_j-Y_iY_j\big).
$$
在第二组变量用 $2z_i z_j=(z_i+z_j)^2-z_i^2-z_j^2$，$z=X+\mathrm iY$。对每个实部应用[子式逐行比较 (2)](../center/factor.md#子式)，第二组取窗 $f=e_i+e_j$ 或单点。证明中只合并两个非负方向，故原式仍适用。首项至多
$$
      C M\left(E^t X_0Y_0 Y_i+E^t X_0Y_0 Y_j\right),
$$
由共同转动按第二点求和给 $C M A/t$。其余项至多 $C(K(i)^2+K(j)^2)$，$K(x)=E^t Y_0Y_x$。红外平方和即给 (4)。

因 $q S_+\to0$ 且 $q\sqrt{S_+}=o(\sqrt q)=o(u^4)$，(4) 积分并用 Gronwall 给
$$
                E^t_q a_0-E^t_0 a_0=o(b_0),                         \tag{5}
$$
这里及下文都先送体积，$S_+^2/V$ 消失。最后一处幂次用 $q=o(m u^{d-2})=o(u^{d-1})$。

## 两侧定标

径向 FKG 和条件圆周比较给 $E_{q,h}a_0\le E_{q,0}a_0\le E^t_q a_0$，且两侧在增加活动键时均不减。于是由 (5)
$$
      E_{q,0}a_0\le 2/N+\tfrac{N-2}{N} A_\kappa(t)+o(b_0).
$$
对固定 $\kappa$ 的下界，将 $q>0$ 先压到任意小的正数，利用[有序点变分选向](profile.md#任意固定比例的极限)，被动零场时所有趋近的聚点只混合活动平面方向，给
$$
    E_{q,0}a_0\ge 2/N+\tfrac{N-2}{N} A_*,
                      \qquad E_{q,0}T\ge \nu_X T .
$$
这里先对每个温度取右侧极限再让温度变化，不需要有序紧段的一致性。已得 (2) 首式，减掉 $E_{0,h}a_0=2/N-2 b_0/N$ 也得 (3) 首式。

用[从单点到真边](cost.md#把单点变化送到键能)的积分式，在保持同一被动场下对 $0\le q'<q$ 有
$$
   0\le E_{q,h}T-E_{q',h}T
               \le C\left(q-q'+E_{q,h}a_0-E_{q',h}a_0\right)
$$
先在有限图成立。这里 $q=o(b_0)$。在零场送 $q'\downarrow0$ 到活动定向面的读数，就得 (2) 后式。带被动场时直接取 $q'=0$ 并用 (3) 首式，证明完毕。

## 两个可直接使用的范围

* 仅关心 (2) 时，设一列 $\kappa$ 的 $m_*=m_*(\kappa)>0$ 趋零，$u_*=A_*^{1/4}$。只要 $q>0,\ q=o(m_*u_*^{d-2})$，逐个选充分小的辅助 $h$ 便得到 (2)，其中误差为 $o(A_*)$。
* 若 $D>149/7$，$m\ge c h^{1/D}$，$q L_*=O(1)$，其中 $L_*=6\kappa b/(hm)\asymp b_0/(hm)$，则有 (1)。确实取 $135/7<d<D-2$，$m\le u$，而 $q/(m u^{d-2})\le C h/u^{d+2}\to0$。因而有 (2)–(3)，若 $q L_*\to0$ 则 $d_{\rm ent}=o(hm)$。这一次没有[原位虚拟横轴的远处截断](far.md)中的小原子前提。

这里只在零被动场上证明了键能相对于定向值的误差小。带场的 (3) 仍允许与 $b_0$ 同阶的摆动，不能由此认定该处的易面无序或有序。
