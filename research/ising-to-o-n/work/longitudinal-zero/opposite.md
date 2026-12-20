# 一条空边和任意两端替换的对边

取整数 $N\ge3$，零场单位球面铁磁，四个不同的底点为 $1,2,3,4$。在 $13,14,23,24,34$ 上各放一个任意有限两端铁磁图，除指定底点外互不相交。允许端点之间直边、平行边或没有作用。$12$ 不放作用。写 $C_{ij}=s_i\cdot s_j$。则
$$
                   \boxed{\operatorname{Cov}(C_{12},C_{34})\ge0 .}   \tag{1}
$$
这允许四条交叉边的有效权全部非指数。对照[四点完全图的对边](../dimer-hit/cubic/tetrahedron.md)，该文允许两条测量边上同时附图，但四条交叉边是通常指数权。本页在四条交叉边任意时只处理一条测量边留空。$N=2$ 已有 Ginibre 不等式，不需本方法。

以下的证明还允许上述五对底点上的有效权取[合格核](latitude.md)或正的连续一致极限，不要求给出替换图。

## 一个两端条件均值

先取两单位向量 $e,f$，记 $z=(1+e\cdot f)/2$、$\alpha=(N-1)/2$。按球面概率乘
$$
        \left(\frac{1+s\cdot e}2\right)^a
        \left(\frac{1+s\cdot f}2\right)^b ,\qquad
                         a,b\in\mathbb Z_{\ge0},
$$
归一化后，记 $s$ 的均值为 $m_{ab}(z)$，记号中省去 $e,f$。设
$$
       A=\alpha+a,\qquad B=\alpha+b,\qquad S=A+B,\qquad
       c=(a-b)/S .
$$
令随机整数 $k$ 按下式的权重抽样，
$$
      w_k=\frac{(\alpha)_a(\alpha)_b z^k}
                   {(\alpha)_k k!(a-k)!(b-k)!},\qquad
              0\le k\le\min(a,b).
$$
$(\alpha)_k$ 表示上升阶乘。置 $T=\mathbb E_w[1/(\alpha+k)]$，$P=2ABT/S-1$。则
$$
 \boxed{\quad
 m_{ab}(z)=\frac{P(z)}2(e+f)+\frac c2(e-f),\qquad P(z)\ge |c| .
 \quad}                                                              \tag{2}
$$
特别是两个方向的系数之差与角度无关。

为证此，给球面方向 $s$ 另配独立的 $R\sim\mathrm{Gamma}(2\alpha,1)$，第二参数为率。对充分小的实 $x$ 和向量 $v$，
$$
     \mathbb E e^{R(x+v\cdot s)}
                   =[(1-x)^2-|v|^2]^{-\alpha}.
$$
确实先提出 $(1-x)^{-2\alpha}$ 后，$|v|^{2j}/(1-x)^{2j}$ 的系数为 $(2\alpha)_{2j}/[4^j j!(N/2)_j]=(\alpha)_j/j!$，由球面偶矩得到。代入 $x=(u+v_0)/2$、$v=(u e+v_0 f)/2$，括号化为
$$
                         D=(1-u)(1-v_0)-zuv_0 .
$$
从 $D^{-\alpha}$ 提取 $u^a v_0^b$ 得 $\sum w_k$。先对向量 $v$ 求梯度后再代入，得到 $\alpha(u e+v_0 f)D^{-\alpha-1}$，它多插入了 $Rs$。固定 $k$，提取同一系数后，$e$ 分量之比为 $B(a-k)/(\alpha+k)$，$f$ 分量之比为 $A(b-k)/(\alpha+k)$，这里是按线性组合读取系数。再除去多出的径向矩比 $\mathbb E R^{a+b+1}/\mathbb E R^{a+b}=S$，得到
$$
                 m_{ab}=\frac{ABT-B}{S}e+\frac{ABT-A}{S}f .
$$
两系数非负，由此得 (2)。共线端点按连续极限理解。

## 一个方差界

下文证明
$$
                     \frac d{dz}\big(zP(z)^2\big)\ge c^2 .            \tag{3}
$$
若 $\min(a,b)=0$，则 $P=|c|$，等号成立。其余取 $0<z<1$，对 $w_k$ 乘 $1/(\alpha+k)$ 再归一化，记新律为 $\pi$。令
$$
           \mu=\mathbb E_\pi(\alpha+k)=1/T,\qquad
           V=\operatorname{Var}_\pi(k),\qquad D_z=z\frac d{dz}.
$$
有 $V=D_z\mu$。写 $a_*=A-\mu,\ b_*=B-\mu$，二者严格正。相邻概率比给
$$
 \mathbb E_\pi[k(\alpha+k)]=z\,\mathbb E_\pi[(a-k)(b-k)],
 \qquad (1-z)V=z a_*b_*-\mu(\mu-\alpha).                              \tag{4}
$$
目标等价于
$$
                  V W\le1,\qquad W=2/\mu+1/a_*+1/b_* .
$$
确实 $P^2-c^2=4AB a_* b_*/(S^2\mu^2)$，其乘 $z$ 后的对数导数 $D_z$ 正是 $1-VW$。

在 $z\downarrow0$ 时 $VW\to0$。若首次达到一，对 (4) 施行 $D_z$，利用 $a_* b_*/V=a_*+b_*+2a_*b_*/\mu$ 得
$$
 \begin{aligned}
 (1-z)\frac{D_zV}{V}
   &=z+\frac{z a_*b_*}{V}-z(a_*+b_*)-2\mu+\alpha\\
   &=z-\alpha+2(1-z)V/\mu .
 \end{aligned}
$$
置 $u_*=V/a_*,v_*=V/b_*,w_*=V/\mu$，故 $u_*+v_*+2w_*=1$。又因 $\alpha\ge1$，
$$
 \begin{aligned}
 D_z\log(VW)
    &=\frac{z-\alpha}{1-z}+2w_*+u_*^2+v_*^2-2w_*^2\\
    &\le -1+2w_*+(1-2w_*)^2-2w_*^2
      =-2w_*(1-w_*)<0 .
 \end{aligned}
$$
这与首次达到一矛盾。故 (3) 成立，也即条件均值长度的平方 $z P^2+(1-z)c^2$ 不减。

## 两个条件独立的自旋

四条交叉边均取上述幂形式，指数可以各异。固定 $e=s_3,f=s_4$ 后，$s_1,s_2$ 条件独立，对应 (2) 的参数记为 $P_1,c_1$ 和 $P_2,c_2$。因此
$$
            \mathbb E[C_{12}\mid s_3,s_4]
                   =zP_1 P_2+(1-z)c_1 c_2 .                         \tag{5}
$$
若某个 $P_i$ 恒零，对应均值为零。否则在开区间两者均正，用 (3) 有
$$
 \begin{aligned}
 \frac d{dz}(zP_1P_2)
 &=\frac12\left[
     \frac{P_2}{P_1}\frac d{dz}(zP_1^2)
     +\frac{P_1}{P_2}\frac d{dz}(zP_2^2)\right]\\
 &\ge |c_1 c_2|.
 \end{aligned}
$$
故 (5) 不减。$C_{34}=2z-1$，对 $34$ 的任何正权都有 (1)。

## 恢复四个任意图

要恢复一般交叉边，不能只把条件协方差逐项求和，还要比较各次幂下的两个均值。在每一条交叉边 $ij$ 上用[两端导数](terminal.md)展开
$$
             K_{ij}(x)=\sum_{m\ge0}
                \frac{2^m K_{ij}^{(m)}(-1)}{m!}
                    \left(\frac{1+x}2\right)^m .
$$
对当前一条交叉边，按各项乘相应的整图配分后归一化，得到一份次数混合。固定次数 $m$ 的均值记为 $\langle\cdot\rangle_m$，则对 $C=C_{12}$ 或 $C_{34}$，
$$
       \langle C\rangle_{m+1}-\langle C\rangle_m
       =\frac{\operatorname{Cov}_m(C,C_{ij})}{1+\langle C_{ij}\rangle_m}
       \ge0 .                                                        \tag{6}
$$
这是[共根图比较](hub.md)的应用。因为每条交叉边与两条测量边分别都有一个公共端点，取它为根后，余下三个底点只构成三角形。该证明对全部合格核同样成立。幂权可用 $(1+\epsilon+x)^m e^{\epsilon x}$ 及正常数归一因子逼近，因每个因子具有所需的导数性质，乘法保持该性质。取极限后各配分仍正，因所有幂权只可能在两端正好相反时为零。

由 (6)，两均值随次数同向变化，故次数混合的第二个协方差项非负。从四个纯幂的情形出发，每次恢复一条交叉边，固定其余仍为幂的次数，使用全协方差公式。四次之后得到 (1)。此法没有要求四个次数在联合配分重权后相互独立或满足格条件。

若 $12$ 本身有非平凡作用，给定 $s_3,s_4$ 后 $s_1,s_2$ 不再独立，(5) 的分解不再直接可用。
