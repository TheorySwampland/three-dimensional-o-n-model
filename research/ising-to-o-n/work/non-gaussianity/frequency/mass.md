# 从正时间取得角流质量，不计接触项

**研究推导，待复核。** 取[短距幂界 (1)](history.md)以及该页的离零极限 $C$。这里给出只用离零两点的质量表示。与[全频表示 (3)](../contact/profile.md#归一的角流测度)相比，不要求横向谱已在当前单位下保持有界。记 $k\in\mathbb R^2,\ \Lambda_M(k)=\sqrt{|k|^2+M^2}$。

## 法向分量

有 $[0,\infty)$ 上的正 Radon 测度 $\rho$ 使
$$
 \boxed{\begin{aligned}
     -C_{00}(t,y)
       &=\int_{[0,\infty)}d\rho(M)
           \int\frac{d^2 k}{(2\pi)^2}
                  \frac{|k|^2 e^{-t\Lambda_M(k)-ik\cdot y}}
                                {2\Lambda_M(k)},\\
     -C_{00}(t,0)
       &=\frac{1}{2\pi t^3}
           \int (1+Mt)e^{-Mt}\,d\rho(M),\qquad t>0,\\
       \rho([0,L])&\le C'(1+L)^{1+\delta}.
 \end{aligned}}                                                      \tag{1}
$$
第二式由极坐标积分，第三式取 $t=1/(1+L)$ 用[点态界 (3)](history.md#有限负能量矩)。这里 $C$ 是真实自旋角流的核，故法向带负号。

以下是第一式的直接谱论证。用
$D=\operatorname{diag}(i,1,1)$，
$F(t,y)=D C(t,y)D$。对反射 $S=\operatorname{diag}(-1,1,1)$ 有 $D^* S=D$。故 $F$ 的正时间 Hankel 核是正核，且对称。由正时间的 Gram 空间、法向正收缩半群和切向平移酉群，得
$$
                F(t,y)=\int e^{-t E-ik\cdot y}\,d\Sigma(E,k) ,
                                                                    \tag{2}
$$
其中 $\Sigma$ 是 $E\ge0$ 上实对称半正定矩阵测度，乘任意 $e^{-a E}$，$a>0$ 后迹有限。具体地，各方向的向量先取正深度 $a/2$，读得 $t\ge a$ 的谱式，乘回 $e^{a E}$。不同深度的测度由唯一性相符。对称性和 Hermitian 性给实性。两点的零散度给
$(E,-k)^{\mathsf T}d\Sigma=0$，左边表示时空列的转置乘矩阵。

## 质量壳

写 $\eta=\operatorname{diag}(1,-1,-1)$。在零、一轴的平面内取无穷小欧氏转动 $(-y_1,t,0)$。用[旋转协变](history.md#连续两点的旋转)，两边乘 $D$ 后
$$
       (-y_1\partial_t+t\partial_{y_1})F
                          =-i(B_1 F+F B_1),
       \qquad B_1=e_0 e_1^{\mathsf T}+e_1 e_0^{\mathsf T}.
$$
对 (2) 左边的算子作用到指数，等于 $i(E\partial_{k_1}+k_1\partial_E)$ 作用到同一指数。因此对任意光滑紧支 $\varphi$，
$$
       \int(E\partial_{k_1}+k_1\partial_E)\varphi\,d\Sigma
             =-B_1\int\varphi\,d\Sigma-\left(\int\varphi\,d\Sigma\right)B_1 .
$$
这里可直接对多项式增长的分布使用 Laplace 和 Fourier 唯一性。确实由 (2) 的迹在 $t=(1+L)^{-1}$ 的界，$0\le E\le L$ 上总变差为多项式量级。乘正时间指数并作时间变量全纯延拓后，只需 Fourier 唯一性。对第二轴同理。

沿线性流积分，结合切向转动，得对保持时间方向的正 Lorentz 变换 $A$ 有
$$
                      \Sigma(AU)=A\Sigma(U)A^{\mathsf T}.
$$
例如写 $A=e^{sB_1}$，将上式的微分等式用于 $\varphi(e^{s B_1}\cdot)$ 即得。因支撑在 $E\ge0$，它必须在闭向前锥内。原点的质量是 Lorentz 不变的半正定矩阵，只能为零，这由把任意方向作任意大的正负推进可见。

在锥上除去原点，按 $M=\sqrt{E^2-|k|^2}$ 分解。为说明无密度假设的用法，可先以 $e^{-E}\operatorname{tr}\Sigma$ 这个有限测度按 $M$ 析取，带入矩阵的 Radon–Nikodym 导数并还原权。对可数稠密的变换和紧支测试使用协变性，再由连续性，得到几乎每个质量上的矩阵测度均协变。每个壳上 $d^2k/(2\Lambda_M)$ 是不变光滑体积，由 $dE\,d^2k$ 以 $E^2-|k|^2$ 切片即得。矩阵测度相对这份体积有光滑密度。确实对恒等元附近一份光滑紧支概率密度平均变换及其矩阵修正，结果仍为原测度。而从变换群到壳上任一点轨道的映射是满秩的，在局部坐标中沿剩余坐标积分得到平滑核。固定紧集只需原测度在另一紧集上的值。

若 $M>0$，在静止点用零散度和空间转动，密度只能是非负常数乘 $\operatorname{diag}(0,1,1)$。写 $P=(E,k)$ 为列，则全壳为非负常数乘 $P P^{\mathsf T}-M^2\eta$，常数中已吸收 $M^{-2}$。若 $M=0$，在 $P=(1,1,0)$ 处，像在 $P,e_2$ 的张成空间。保持 $P$ 的 Lorentz 变换在这个空间中包括 $e_2\mapsto e_2+bP$ 的全部剪切，故不变半正定密度只能是 $P P^{\mathsf T}$ 的非负倍数。剪切可在另一个光向量 $Q$（满足 $P^{\mathsf T}\eta Q=1$ 且垂直 $e_2$）上补为 $Q+b e_2+b^2P/2$。法向分量在两种壳上都为常数乘 $|k|^2$，把所有常数和 Fourier 规范并入 $\rho$ 即证 (1)。

## 缝流的反射谱

对切向窗 $\xi$ 令
$$
      d\lambda_\xi(E)=
        \int d\rho(M)\int\frac{d^2k}{(2\pi)^2}
          |\widehat\xi(k)|^2\frac{|k|^2}{2\Lambda_M(k)}
                                  \delta_{\Lambda_M(k)}(dE).
                                                                    \tag{3}
$$
则对每个 $t>0$，
$$
    \lim_R\left\langle d_R b_R(\xi),
                  e^{-t H_R}d_R b_R(\xi)\right\rangle
                   =\int e^{-tE}\,d\lambda_\xi(E).
$$
对格点时间这是按[离零收敛 (5)](history.md#连续两点的旋转)求和，一般时间用正谱在左右整步夹逼。尤其所有紧支复光滑窗均有
$$
       \int(1+E)^{-s}\,d\lambda_\xi(E)\le C'_s\|\xi\|_{C^1}^2
                        \qquad(s>\delta) .                         \tag{4}
$$
这是[负能量矩 (2)](history.md#有限负能量矩)的极限，常数允许依赖支撑大盒。
