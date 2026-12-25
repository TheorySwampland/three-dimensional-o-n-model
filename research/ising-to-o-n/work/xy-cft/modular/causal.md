# 单个倍率的实投影与因果反卷积

**研究推导，待复核。** 给[同一枚轴窗](gain.md)取 $g\ge0$，$g$ 非零，$\widehat g$ 严格正的条件可照[双自相关](../recurrent/outer.md#记号和结论)同时满足。二点已为无接触纯幂，$1/2<\Delta<1$，暂不要求任何高阶精确伸缩。

## 结论

在[增益式 (1)](gain.md#一个有号平均)中只需
$$
                         G(0)=0 .                                    \tag{1}
$$
则所有磁矩共形。因而若还未知纯幂，在[严格指数的非高斯复返样本](../recurrent/tip.md)上，原来的有号平均可以换成
$$
  \boxed{\quad
       \liminf_{T\to\infty}\frac1T\int\chi(s/T)B(s)\,ds
                        +G(0)\le0 .\quad}                             \tag{2}
$$
尺度平均只测轴二点。含高阶磁词的额外读数只在**原样本、原倍率、原窗**上取值。此条件尚未从临界 XY 证明。

## 真实余向量

将锥尖平移至零。记 $L$ 为过去半线上的一次实空间，$E$ 为整个过去锥的自伴磁词实闭包。$x=T(-Y e_0)X_0(g)$，$p_L$ 为实正交投影。由 (1) 和实磁词稠密性，
$$
            y=x+i p_L(ix)=J\operatorname{sech}(\pi K)x
                  \ \in E^\angle ,
        \quad K=-\frac1{2\pi}\log\delta_L .
$$
此处 $\angle$ 表辛补，$J$ 是 $L$ 的模共轭，见[实逆滤波](gain.md#以伸缩恢复类时相位)。这次只知道一个向量在辛补内，不能预先沿几何伸缩移动它。可用的是所有未来平移，因为过去平移保持 $E$。

在 $L$ 的复空间中 $V_t=e^{itK}$ 为倍率 $e^{-t}$ 的几何伸缩。由纯幂二点，$JV_t x$ 等于 $e^{-i\pi\Delta}$ 乘一枚未来窗的一次向量。用
$$
       \operatorname{sech}(\pi K)
           =\frac1{2\pi}\int\operatorname{sech}(t/2)V_t\,dt
$$
并换 $v=e^{-t}r$，得
$$
  y=e^{-i\pi\Delta}X_0(k),\qquad
  k(v)=\mathbf1_{v>0}\frac{v^{\alpha-1}}{\pi}
        \int_{Y-R}^{Y+R}\frac{g(Y-r)r^{1-\alpha}}{r+v}\,dr,\qquad
            \alpha=\Delta+\tfrac12\in(1,3/2).                         \tag{3}
$$
换元可先截断 $t$。向量积分按酉性绝对收敛，时间窗在普通 $L^2$ 中由 (3) 非负上盖收敛，因为两端为 $O(v^{\alpha-1})$ 和 $O(v^{\alpha-2})$。两种极限在每个正紧能量段相同。公式中 $r$ 有严格正下界。

## 实的因果逆

给任何实 $h\in C_c^\infty((0,\infty))$，有实 $\psi\in L^1(\mathbb R)$ 支在 $[0,\infty)$，使
$$
                           \psi*k=h .                                \tag{4}
$$
这里没有断言存在单个有界卷积逆。对每枚所需的光滑测试分开构造。

写 $L_k(z)$ 为 $k$ 的 Laplace 变换，$\Re z>0$。由 (3)，
$$
   L_k(z)=\frac{\Gamma(\alpha)}{\pi}\int g(Y-r)r^{1-\alpha}
                   \int_0^\infty e^{-rw}(z+w)^{-\alpha}dw\,dr .      \tag{5}
$$
固定 $z$ 时所有复幂的辐角落在宽至多 $\alpha\pi/2<\pi$ 的区间。因 $g\ge0$，模有正下界乘绝对值积分。在闭右半平面去掉零点上，$|z+w|\asymp |z|+w$。所以
$$
 |L_k(z)|\asymp
 \begin{cases}|z|^{1-\alpha},&|z|\le1,\\
               |z|^{-\alpha},&|z|\ge1,\end{cases}
 \qquad
 |L_k^{(j)}(z)|\le C_j |z|^{-j}|L_k(z)|\quad(j=1,2).
$$
同样的公式给虚轴上的非零点边值。它也是普通 $L^2$ Fourier 变换的代表，因 $e^{-\epsilon v}k(v)\to k(v)$ 于 $L^2$。

令 $Q(z)=L_h(z)/L_k(z)$，取 $\widehat\psi(p)=Q(-ip)$，Fourier 指数用 $+ipt$。它在虚轴上满足共轭对称，$Q(0)=0$。右半平面内 $Q$ 全纯，大 $|z|$ 时任意次幂衰减，因 $h$ 光滑紧支且离零有隙。逆变换移线向右得 $\psi=0$ 于负半轴。小圆绕开原点时贡献趋零。近零有
$$
         |\partial_p^j Q(-ip)|\le C |p|^{\alpha-1-j},\qquad j=0,1,2 .
$$
对 $v\ge1$，在 $|p|\le1/v$ 直接积分，其余分部两次，包括端点项得 $|\psi(v)|\lesssim v^{-\alpha}$。故 $\psi$ 可积。由 Fourier 乘积得 (4)。

## 取回全部未来测试

辛补的未来平移稳定性与 (4) 给
$$
        \int_0^\infty\psi(v)T(ve_0)y\,dv
                  = e^{-i\pi\Delta}X_0(h)\in E^\angle .
$$
积分以实权在 Hilbert 范数绝对收敛，等式在能量谱上逐点成立。再用任意未来平移，把紧支时间窗缩到严格未来的任一点，与每个光滑自伴磁词配对时极限存在，见[单窗的最后一步](one.md#从一枚向量恢复全部类时相位)。这给[类时相位](phase.md)并推出共形。整个过程中没有假设 $E$ 标准，也没有要求知道全词模群的作用。
