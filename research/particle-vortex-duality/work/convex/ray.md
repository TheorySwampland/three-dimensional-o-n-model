# 局部可积散度的唯一极小磁通

**研究定理，推导待复核。** 用[散度费用与共同校准](calibration.md)。这里以截断差商加强[正则散度的唯一性](renormalize.md)。原 GG 任意实质量 $t$，不要求正的零动量留数，也不假设恒源压强在非零点可微。

## 结论

假设存在一份有限费用可行场，则
$$
   \boxed{\qquad
      f\in L^1_{\rm loc}(\mathbb R^3)
        \quad\Longrightarrow\quad
      \operatorname*{argmin}_{\operatorname{div}v=f}\int A(t,v)
                         \ \text{为单点}.
       \qquad}                                                      \tag{1}
$$
特别，对任意具有局部可积密度的[中性面积增长散度](../current/transport.md#结论)，原点阵在不另加实源时的宏观磁通有唯一确定值，所有固定光滑窗的联合矩取该场的相应乘积，对于强分布拓扑下偏离任一开邻域的事件有严格正的体积代价。这由好大偏差和[未归一磁源上界](../current/array.md#闭集上界)即得。磁窗压强在零倾斜处有全部方向的导数，见[导数公式 (1)](stability.md#固定参数的磁窗偏导)。

证明仅需 $A$ 的径向性、有限凸性、二次下界及[增长界 (1)](calibration.md)，无须对 $f$ 的符号或支撑形状限制。先证明更局部的结论。

## 在正则区保留对偶向量

设两份极小场为 $v+b,v-b$。于是 $\operatorname{div}v=f$，$\operatorname{div}b=0$。按[共同校准](calibration.md#共同校准)取 $H=\nabla p$，$p\in W^{1,2}_{\rm loc}$，
$$
                   v+b,\ v-b\in\partial G(H).
$$
取任意开集 $\Omega$，只要求 $f|_\Omega\in L^1_{\rm loc}(\Omega)$。对任何有界连续函数 $\Phi:\mathbb R^3\to\mathbb R$，有
$$
              \boxed{\quad
                   \operatorname{div}\big[\Phi(H)b\big]=0
                                 \quad\text{在 }\Omega .
                    \quad}                                        \tag{2}
$$
这里即使 $\Phi$ 只在梯度的某一小片取值，仍能在该片上保留无散性。

记 $\delta_z p(x)=p(x+z)-p(x)$。次梯度的单调性应用于 $x+z$ 处的 $v(x+z)$ 和 $x$ 处的两份端点，得
$$
       M_z(x)=\delta_z v(x)\cdot\delta_z H(x)
                    \ \ge\ |b(x)\cdot\delta_z H(x)| .             \tag{3}
$$
固定一个单位向量 $e$，取 $\epsilon>0$，$z=\epsilon e$，$d_{\epsilon,e}p=\delta_z p/\epsilon$。取非负 $\chi\in C_c^\infty(\Omega)$。对截断 $T_K\in C^\infty(\mathbb R)$ 要求有界、导数非负且有界，在 $[-K,K]$ 上取恒等映射。

用 $\chi T_K(d_{\epsilon,e}p)$ 测试 $\operatorname{div}\delta_z v=\delta_z f$，则
$$
 \begin{aligned}
  0&\le\int\chi\,
            |b\cdot\nabla T_K(d_{\epsilon,e}p)|\\
   &\le \epsilon^{-1}\int \chi T_K'(d_{\epsilon,e}p) M_z\\
   &=-\int T_K(d_{\epsilon,e}p)
                     \left(\chi\,\delta_z f+\nabla\chi\cdot\delta_z v\right)
      \ \longrightarrow\ 0 .                                      \tag{4}
 \end{aligned}
$$
对固定 $K$，最后一步正是 $f,v$ 在紧集的 $L^1$ 平移连续性，平移量取到小于到外区的余地。测试合法，因为它是有界紧支的 $W^{1,2}$ 函数，局部光滑化给 $W^{1,2}$ 强收敛，在 $f$ 项又有一致上界及几乎处处收敛。式 (4) 不要求未截断的势差在 $f$ 下可积。

取三个坐标方向，记各 $T_K(d_{\epsilon,e_j}p)$ 组成的向量为 $Y_{\epsilon,K}$。先取 $\Phi$ 光滑有界、导数有界，在 $\operatorname{div}b=0$ 中使用 $\varphi\Phi(Y_{\epsilon,K})$，$\varphi\in C_c^\infty(\Omega)$。所有导数落在 $\Phi$ 上的项由 (4) 趋零，只需取 $\chi$ 在 $\varphi$ 支撑上等于一。差商在局部 $L^2$ 中趋于 $H_j$，故
$$
                 \int\Phi(T_K(H))\,b\cdot\nabla\varphi=0,
$$
$T_K$ 在各分量上分别使用。送 $K\to\infty$ 再用有界逐点逼近得 (2)。

## 全空间的消失

由径向性及 $G$ 在零处可微，存在实函数 $\lambda$ 使
$$
      b=\lambda H,\qquad |b|\le |v|,\qquad \lambda=0
                                      \ \text{于 }\{H=0\}.
$$
用[校准界 (3)](calibration.md#共同校准)，
$$
            \int|\lambda||H|^2\le 3\int A(v)<\infty .               \tag{5}
$$
取光滑 $\zeta$ 紧支于 $\mathbb R^3\setminus\{0\}$ 的梯度值域。故 $\zeta(H)b$ 和 $\zeta(H)\lambda$ 都在 $L^1$。若 $\Omega$ 是全空间，任意 $k\in\mathbb R^3$ 及 $u>0$，在 (2) 中取
$$
            \Phi(h)=\zeta(h)\,\frac{k\cdot h}{(k\cdot h)^2+u^2}.
$$
所用无散场可积，在频率 $k$ 处取 Fourier 变换得
$$
            \int e^{-ik\cdot x}\,\zeta(H)\lambda
                          \frac{(k\cdot H)^2}{(k\cdot H)^2+u^2}=0.
$$
对几乎所有 $k$，$k\cdot H=0$ 在 $|\zeta(H)\lambda|\,dx$ 下是零集。确实固定 $H(x)\ne0$ 后坏频率只在一个平面，故由 Fubini 即得。送 $u\downarrow0$，得到可积函数 $\zeta(H)\lambda$ 的 Fourier 变换几乎处处为零。因而它本身为零。取可数个切口覆盖非零值域，得 $b=0$，证明 (1)。
