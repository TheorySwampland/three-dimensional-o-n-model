# 改变一个物理荷的统一能带代价

**研究推导，待复核。** 在三维临界最近邻自由 XY 的任一伸缩不动磁聚点上，用[完整物理共形表示](group.md)。$G$ 是物理紧交换群，$d_\eta$ 是实际出现的物理特征标 $\eta$ 的最低径向能级，$E_L=\mathbf1_{D\le L}$，$D$ 是完整径向能量。常数统一于场及荷。

## 结论

给 $L\ge0$ 和出现的 $\eta$，有同一有界线性算子 $W$，满足
$$
 \boxed{\begin{aligned}
      &\|W\|\le1,\qquad W(E_L\mathcal K_\alpha)
           \subset E_{C(1+L)(1+d_\eta)}\mathcal K_{\alpha\eta},\\
      &\|Wv\|\ge\tfrac12\|v\|
                             \qquad(v\in E_L\mathcal K) .
 \end{aligned}}                                                       \tag{1}
$$
第一行对所有 $\alpha$ 同时成立。于是任意两荷的乘积也出现，
$$
  \boxed{\quad
     1+d_{\alpha\eta}\le C'(1+d_\alpha)(1+d_\eta),\qquad
     \dim E_L\mathcal K_\alpha
        \le\dim E_{C(1+L)(1+d_\eta)}\mathcal K_{\alpha\eta}.
   \quad}                                                            \tag{2}
$$
逆荷由[单位盘模共轭](fusion.md#可选保正的制备)给出，底能不变。因而 $\log(C'(1+d_\alpha))$ 满足三角不等式，且按[全物理带秩界](../copy/purity.md)，其每个有界下水平集都有统一有限的势。这里没有对整个群断言有限生成。

## 两个相反的局部制备

令 $M_r$ 为时零半径 $r$ 开盘代数，$L_s$ 为长度乘 $s$ 的真实伸缩。固定 $\epsilon=1/100$。由[线性准备半径](../copy/frame.md#放大一次只需线性半径)，$R=C_0(1+L)$ 时，任一 $v\in E_L\mathcal K$ 的单位向量有一枚收缩 $X_v\in M_R$ 使 $\|X_v\Omega-v\|\le\epsilon$。该处证明把 $C_0$ 取得充分大即给此精度，取 $C_0\ge2$。再令 $S=C_0(1+d_\eta)$，取 $\bar\eta$ 荷单位底态 $w$，按相同结论有收缩 $Y\in M_S$ 使 $\|Y\Omega-w\|\le\epsilon$。以 Haar 平均取 $\bar\eta$ 分量后可令 $Y$ 本身也带此荷。

设 $I$ 为[平面反演](inversion.md#结论)。取
$$
    a=(2S)^{-1},\quad b=2R,\quad \delta=R/(2S),\qquad
    X'=L_a X_v L_a^*,\qquad Y'=L_b IY I^* L_b^* .
$$
$X'\in M_\delta$，$Y'\in M_{4\delta}'$。因反演将 $g\in G$ 送到 $g^*$，$Y'$ 带荷 $\eta$，与 $v$ 无关。它们均为收缩且对易，包括伴随。用 $(1-X'^*X')(1-Y'^*Y')\ge0$ 得
$$
      \|X'Y'\Omega\|^2
          \ge\|X'\Omega\|^2+\|Y'\Omega\|^2-1
          \ge2(1-\epsilon)^2-1 .
                                                                    \tag{3}
$$
特别 $\zeta=Y'L_a v$ 同左侧向量相距至多 $\epsilon$。

## 用短径向时间判断尾部

记 $U_t=e^{itD}$，$Z_t=U_t ZU_t^*$。当 $|t|<c\min(\delta,\delta^{-1})$ 时，$X'_t$ 与 $Y'$ 仍对易。事实上径向时间的共形向量场在两条径向光坐标 $\tau\pm|y|$ 上的速度均为 $(1+x^2)/2$，从[两根时间方向 (1)](group.md#全部物理荷上的盘模量)可直接算出。故 $|x|\le\delta$ 在这段时间内留在 $|x|<3\delta$，可用公共正则图搬动整个内盘。外部盘无需作几何换图。

在该区间将 $X'_t Y'_t-X'Y'$ 从右向左作差，并在第二项移过 $Y'$，得到
$$
 \begin{aligned}
     \|(U_t-1)X'Y'\Omega\|
          &\le\|(U_t-1)X'\Omega\|+\|(U_t-1)Y'\Omega\|\\
          &\le4\epsilon+C|t| RS .
 \end{aligned}                                                       \tag{4}
$$
第二步分别用 $L_a v,L_b Iw$ 逼近。因为 $I$ 保持 $D$，且
$$
                 L_s^* D L_s=(s^{-1}H+s C_{\rm inv})/2,\qquad
                  C_{\rm inv}=IHI^* ,
$$
由[有限带线性界](cone.md#热平移给出的图核心)，$\|DL_av\|\le C S(1+L)$ 及 $\|DL_b Iw\|\le C R(1+d_\eta)$。这正是采用不同伸缩率的原因。

取 $T=c_1/(RS)$，$c_1>0$ 充分小，则 $0\le t\le T$ 都在上述区间，且由 (4) 有 $\|(U_t-1)\zeta\|\le1/4$。在此区间取平方平均，频率 $h\ge2/T$ 上 $2(1-\cos(ht))$ 的均值至少为一。故 $\|(1-E_{2/T})\zeta\|\le1/4$。结合 (3)，$W=E_{2/T}Y'L_a$ 满足 (1)。证明只用每个输入分别存在的 $X_v$，不要求把制备选作线性映射。
