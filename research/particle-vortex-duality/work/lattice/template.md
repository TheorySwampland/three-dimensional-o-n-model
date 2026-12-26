# 只用一对磁腿制备固定精度幂

**条件引理，研究推导，待复核。** 在[临界匹配](fourpoint.md#两份读数)的 XY 端取 $\Delta,B_J$，$1/2<\Delta<3/4$。以下提取正时间的一枚净流。采用[升温局部误差](../radial/thermal.md#局部误差严格优于一次)的热尺度。

## 一张有限表

令 $\psi$ 是非负光滑径向函数，支在 $1/2<|v|<1$，$\int\psi(v)v_i v_j\,d^3v=\delta_{ij}$。用位置互异的单位点腿 $Z,\bar Z$ 定义
$$
 \begin{aligned}
    x_\pm&=z\pm h v/2,\\
    P_{h,i}(z)&=\int \psi(v)v_i |v|\,
                \frac{(h|v|)^{2\Delta-2}}{8\pi B_J}
        \left\{Z(x_+)\bar Z(x_-)-Z(x_-)\bar Z(x_+)\right\}\,d^3v .
 \end{aligned}
$$
在各自模型中，$P$ 同净流一样按轴向量作反射共轭。由[反对称模板](../radial/template.md#结论)及[净流方向](fourpoint.md#怎样只用四个点)，在临界径向空间中 $P_{h,i}$ 的维数二投影就是 $i\mathcal J_i$，且没有低于二的投影。积分的角归一用 $\int\psi(v)v_i v_j\,d^3v$。

任取 $A>0$。由[径向能级有限维](../../../ising-to-o-n/work/xy-cft/stress/volume.md)，可用
$$
       P^{[A]}_{h,i}
            =\prod_{2<d\le 2+A}
                 \frac{\mathcal B-2^{2-d}}{1-2^{2-d}}\ P_{h,i},
                      \qquad \mathcal B P_{h,i}=P_{h/2,i},
$$
乘积只列不同的径向能级。其余谱在 $h$ 上按 $h^{D-2}$ 换算，故在半径 $a$ 的球心，$0<h\le a/2$ 时，
$$
             \|P^{[A]}_{h,i}-i\mathcal J_i\|_{\rm rad}
                           \le C_A a^{-2}(h/a)^A .                 \tag{1}
$$
这与[有限磁词的制备 (3)](../radial/purity.md#固定磁腿数的任意精度制备)同一取差，初始模板只用两腿。以球至半空间的收缩，(1) 对距离镜面 $a$ 的点制备同样成立。

## 缩窗

取[平均镜距](laplace.md#结论)中的固定 $b$，法向 $n=e_0$。在尺度 $r$、高度 $r/2$ 用
$$
 \begin{aligned}
          Y_r&=r^2\int b(x-n/2)Y_0(rx)\,d^3x,\\
          P_{r,\delta}&=r^2\int b(x-n/2)
                             P^{[A]}_{\delta r,0}(rx)\,d^3x ,
                  \qquad 0<\delta\le1/8.
 \end{aligned}
$$
这里 $Y_0$ 为法向点密度，按紧支窗读。XY 和 GG 分别用自己的单位磁腿。

$P_{r,\delta}$ 用局部腿 $r^\Delta Z(rx)$ 展开只含 $O_A(1)$ 项，每项积分权上确界至多 $C_A\delta^{-5}$，位置间隔至少 $c_A\delta$。这是从 $(x,v)$ 到两端位置的 Jacobian 和模板前因子，反射两组的距离还有固定正下界。故临界及热态 XY 分别有
$$
 \begin{aligned}
       \|Y_r-P_{r,\delta}\|_{\theta,c}^2
                  &\le C_A\delta^{2A},\\
       \|Y_r-P_{r,\delta}\|_{\theta,\tau}^2
                  &\le C_A(\delta^{2A}+r^p\delta^{-K}),\qquad 0<r\le1,
                                                                    \tag{2}
 \end{aligned}
$$
其中 $p>1$ 按[固定腿误差](fixedleg.md#结论)，$K$ 可取与 $A$ 无关的有限数。确实第一式用 (1)。第二式展开平方，纯点用[温差 (2)](fixedleg.md#结论)。带流项可直接用[局部响应误差](../radial/thermal.md#同尺度的短距极限)，将平滑的两腿联合权作有限盒上的 Fourier 展开。所需绝对系数和只付固定阶导数，每一次只多付 $C_A/\delta$，读数按磁窗上确界。

## 从一个小尺度序列传到任意固定高度

用齐次 XY 的实际升温极限，或 GG 在[同列上界](fourpoint.md#两份读数)下的齐次红外聚点。后者的带荷矩界也可从较高质量的共同上界按实指数序传递。若有
$$
      r_j\downarrow0,\qquad \delta_j=c r_j^\epsilon,\quad
      \|Y_{r_j}-P_{r_j,\delta_j}\|_{\theta}^2=o(r_j),               \tag{3}
$$
常数 $c$ 可在固定正紧段内变化，则对任意固定正时间位置及任一分量，
$$
      [Y_i(z)]-\big[P^{[A]}_{\delta_j r_j,i}(z)\big]
                              \longrightarrow0
                    \quad\text{于平面反射范数}.                    \tag{4}
$$
对高度离零有正下界的位置一致。

这是[从热隙尺度传递到固定高度](../radial/purity.md#从热隙尺度传递到固定高度)的同一论证。核对它在 GG 中的适用性。固定 $h=\delta_j r_j$ 时，未涂抹的差点 $R_{h,i}=Y_i-P^{[A]}_{h,i}$ 在高度大于 $h$ 时有反射向量，平移满足同一正半群。互离点核及反射正性从[分离紧性](fourpoint.md#互离核的紧性)传下，实际的[共同旋转](../radial/rotation.md#结论)使时间间隔大于 $2h$ 的差点二点有向量协变律，反射两次的轴向量符号相消。向量乘 $1/i$ 后可用极向量的 Wick 因子。

故按[开时间带上的 Lorentz 谱 (7)](../radial/purity.md#为什么允许用-lorentz-谱分解)，法向反射平方的分量因子为
$$
        (|k|^2 d\sigma_h(M)+E^2 d\lambda_h(M))
                      \frac{d^2 k}{(2\pi)^2 2E},\qquad
             E=\sqrt{|k|^2+M^2},
$$
两测度均非负。此处不需假定差点守恒。可直接对 $h$ 以上高度的向量值平移核用该页的谱证明，因无穷小旋转恒等式在时间差 $>2h$ 的开集成立，热推进给所需 Fourier–Laplace 变换。取 $|k|\asymp c_0/r_j$、$M\le1/r_j$，以 $c_0$ 充分小，窗 $b(x-n/2)$ 的横向 Fourier 和纵向 Laplace 联合因子模有正下界。确实余弦在支撑上严格正，Laplace 费用一致有界。乘两窗的 $r_j^4$ 后，范数平方至少
$$
                c' r_j(\sigma_h+\lambda_h)([0,1/r_j]).
$$
故这一段的质量总量趋零。任意固定正高度处，该段每个分量的范数平方也趋零。其余质量从半高度传播付 $e^{-c_z/r_j}$，半高度的范数至多 $O(h^{-C})$。后者只用流轴二点有界及磁四点近碰撞的固定幂，按升温 XY 四点匹配或相应上盖即可。这给 (4)。
