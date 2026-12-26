# 单层旋转的格步能量律不需要柱曲率假设

**格点定理，研究推导待复核。** 对三维 $\beta_\chi$ 最近邻零场自由 XY，沿用[旋转能量律](levy.md)记号。只取[薄板相位](wafer.md)中的无条件指数 $\alpha>0$。对任意实 $f\in C_c^\infty(\mathbb R^2)$ 和 $u$ 固定，
$$
  \boxed{\quad
    \sup_{0\le l\le R^\alpha,\ l\text{ 整数}}
          \big\| e^{q(f)v(l)}P U_R(f) A^l U_R(f)^*P-P\big\|
                           \le C_{u,f} R^{-\alpha}.
       \quad}                                                       \tag{1}
$$
其中 $P=\mathbf1_{-\log A\le u/R}$，$U_R(f)$ 为真实单层局部转角，$q(f)=\int|\nabla f|^2$。因此[全部有界连续能量读数 (2)](levy.md#能量律)无条件成立，极限仍是同一正跳过程。任意输入低能态有相同的极限，不用挑格距子列。

## 真流谱

设[磁二点严格上幂](../../large-charge/magneticpower.md)为 $1+\eta$，$0<\eta<1/2$。由[电流上幂 (4)](../../infrared/plane.md#从自旋异常指数到电流增益)取代四次衰减，横向总和
$$
            a_n=\sum_z E[j_1(0,0)j_1(n,z)]
                          \le C(1+n)^{-1-\eta}
$$
仍可和，整格电流每行也绝对可和。因此[零动量谱与求和式 (4)](levy.md#横向零动量谱)照旧。该处为排除 $s=0$ 原子的逆一步估计，用[固定盒的半周偶比较 (1)](../channel/quadrupole.md)及二荷二点至多普通二点的平方即可。真实局部函数 $w_*$ 的平面协方差按 $C(1+|z|)^{-2-2\eta}$ 求和。于是无条件仍有 $a_n=\int_{(0,1)}s^n d\nu(s)$，
$$
         v(t)=\frac14\int_{(0,1)} (1-s^t)
                                  \frac{(1+s)^2}{(1-s)^2}\,d\nu(s).
$$
相应正跳和几乎处处有限。

## 薄带计算

[选角与精确方差 (6)](levy.md#两次跳动之间的一层薄带)是代数式。只在水平键赋相位 $b_{i,x}=f((x+e_i)/R)-f(x/R)$，首尾各读朝向带内的半权，其余水平层全读。用[薄板的算子界 (2)](wafer.md#结论)得
$$
         \|e^{V_l/2}P U_R(f) A^l U_R(f)^* P-P\|
                          \le C_{u,f} R^{-\alpha} .
$$
在同一方差计算中用 $3+\eta$ 次衰减，无须二阶余项，只按绝对值对所有水平位移 $z$ 求和。$|z|\le R$ 时把平移后的梯度内积换为零位移付 $C_f(1+|z|)/R$；其余用常数。积分二维壳得到
$$
          \sup_{m,n}|E J_m J_n-q(f)a_{|m-n|}|\le C_f/R.
$$
故 $V_l/2=q(f)v(l)+O_f((1+l)^2/R)$。这就给 (1)。对 $l=0$ 两次转动本已抵消。

## 无条件的时间范围

对 $l\ge1$ 有
$$
      c\log(2+l)\le v(l)\le C_\eta(1+l)^{1-\eta}.                   \tag{2}
$$
下界取 $q(f)>0$ 的固定形状。[真实层正弦抑制 (1)](../charge/rotation.md#压缩与实际整面律)给
$$
  \langle\Omega,U_R(f)A^l U_R(f)^*\Omega\rangle
    \le \| A^{\lfloor l/2\rfloor}U_R(f)^* A^{\lfloor l/2\rfloor}\|^2
             \le e^{-c\log(2+l)}
$$
对 $6\le l\le R^\alpha$ 成立。用 (1) 送 $R\to\infty$，较短时间用正谱积分与 $v(1)>0$。上界可直接用零动量的 Fourier 表达式，
$$
   v(l)=\tfrac12\int_{-\pi}^{\pi}
         \left|\tfrac{1+e^{\mathrm i t}}2
                 \sum_{j=0}^{l-1} e^{\mathrm i j t}\right|^2
                         \widehat K_{11}(0,0,t)\,\frac{dt}{2\pi}.
$$
确实括号为首尾半权的 Fourier 和，$K_{11}$ 是第一水平向的净流协方差。其 Fourier 变换在原点附近为 $O(|t|^\eta)$，用指数和的 $\min(l,C/|t|)$ 界即可。

若另有[非零全格距极限](../normalization.md)，则按[非零频率的严格小量](../amplitude/spectrum.md)进一步有
$$
                           v(l)=o(X_l/l) .
$$
在 $|t|\asymp1/r$ 的档中用 $\widehat K_{11}=o(X_r/r^2)$，该档至多 $o(X_r/r)\min(1,l^2/r^2)$。因 $X_r/r$ 正规变化的指数在 $(0,1)$ 内，按二幂求和得到断言。若另有标准柱曲率上界，则可用[全部 $l=o(R)$ 的版本](levy.md)，且 $v(l)=M_l+O(1)$ 有对数上界。这里无条件地证明了极限律和小幂热时间的相对误差，未由此得出对数上界。
