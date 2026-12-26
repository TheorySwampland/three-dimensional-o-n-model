# 在整个一阶 Sobolev 测试空间上同时作法向比较

**研究推导，待复核。** 取[分段法向指数](interval.md#一个分段指数)的三维自由 XY 伸缩协变极限，分量二点 $\delta_{ij}|x-y|^{-q}$，$1<q=2\Delta<2$，无接触。令
$$
       L=1+\log(1/s),\qquad m=\lceil\log_2(2+L)\rceil,\qquad
          p=s^{-1}m^{-40},\qquad d=1/p .
$$
考虑空间向量
$$
         U(x)=\mathcal A_x(\Psi_x),\qquad
         \Psi_x=s^\Delta\Phi(x+s\,\cdot).
$$
各个 $\mathcal A_x$ 都是[有界的局部空间向量](interval.md#一个分段指数)，$\mathcal A_x(\Psi\circ R)=R^{-1}\mathcal A_x(\Psi)$。另要求关于参数 $x$ 紧支，至二阶的参数导数也一致有界。只对模板参数求导，始终固定输入 $\Psi$。取一个固定大立方体 $D$ 包含参数支撑的单位邻域。以下常数可随这些上界变化。

## 结论

取任一确定的有限掩膜族，对数大小 $o(p)$。各个 $0\le b\le1$ 满足
$$
           \|\nabla b\|_2\le C_* m\sqrt{ps},\qquad
           \|b f\|_{H^1}\le C_* m\|f\|_{H^1}.
$$
用整个 $\mathbb R^3$ 的非齐次 Sobolev 范数。写 $Y=bU$，$E=\|Y\|_{H^{-1}}$，向量范数按分量平方和。除去概率 $e^{-cp}$，对所有这些掩膜、所有 $f\in H^1(\mathbb R^3;\mathbb R)$、每个分量 $i$ 同时有
$$
 \boxed{\quad
   \left|\int f Y_i\right|
        \le C\sqrt{ps}\left(\sum_j\|f Y_j\|_{H^{-1}}^2\right)^{1/2}
            + C_1\big(\sqrt{s E}+s m^{21}\big)\|f\|_{H^1}.
       \quad}                                                       \tag{1}
$$
第一项的 $C$ 可与 $C_*$ 无关。$C_1$ 可依赖 $C_*$。允许固定有限份模板族同时使用。后文将由 (1) 把一次掩膜更新后的负阶范数压到 $\sqrt{s E}$ 加小误差。这里说明为何在真实联合律下即使测试维数无限，也只付这个量。

## 小尺度的误差

对 $V$ 记
$$
             E_d(V)^2=\int
                    \frac{|\widehat V(\eta)|^2}{d^{-2}+|\eta|^2}
                                                     \,d\eta .
$$
除去概率 $e^{-c p}$，
$$
                   E_d(U)\le C\sqrt{s d},\qquad
                   E_d(Y)\le C_1\sqrt{s d} .                       \tag{2}
$$
先看第一式。取 $C s\le h\le d$ 的二幂，用边长 $h$ 的立方格对 $U$ 作分块平均，记 $U_h$。对分量 $i$ 在每条 $i$ 轴方向的方柱中取长 $h$ 的连续小块，共 $J\asymp 1/h$ 块，盖过 $D$。每个小块的均值记为 $Z_j$，先把模板的法向参数冻在块中央，代价 $O(h)$。对任一实 Euclid 单位向量 $a\in\mathbb R^J$，[分段指数 (1)](interval.md#一个分段指数)给
$$
            E\exp\left(t\sum_j a_j Z_j\right)
                         \le \exp(C J+C t^2 s/h).
$$
确实法向权是每段 $t a_j/h$，切向权积分有统一上界。对单位球取大小至多 $5^J$ 的半径 $1/2$ 网，故除去概率 $e^{-cJ}$，$\sum_j Z_j^2\le C J s/h$。所有方柱、分量和尺度可取并，因为 $J\gtrsim p$。恢复真实参数，得到
$$
                         \|U_h\|_2\le C(\sqrt{s/h}+h).
$$
从最接近 $d$ 的较小二幂逐级细分。每个相邻平均差在上一级的每只立方体内积分为零，在 $E_d$ 中只付 $C h$ 乘其二阶范数，由逐块 Poincaré 即可。最粗平均付 $d$ 倍，最细层余项付 $O(s)$。几何求和给 $E_d(U)\le C(\sqrt{s d}+d^2)$。

由 Fourier 乘子，$E_d$ 等价于热积分平方 $\int_0^{d^2}\|P_t U\|_2^2dt$ 的平方根，$P_t=e^{t\Delta_x}$。$|U|$ 一致有界，故
$\|P_t(bU)-bP_t U\|_2\le C\sqrt t\|\nabla b\|_2$，由平移差积分即得。由此第二式至多再付 $C d^2\|\nabla b\|_2$，证 (2)。

## 两份分段平均

取方向 $\omega$，用高度轴上等距 $d$ 的格和均匀起点 $v\in[0,d)$。记 $P=P_{\omega,v}$ 为只对法坐标的分段平均。在 $x$ 处，实际读数保持中心 $x$，把法向段内的**模板参数和掩膜**一起平均。写
$$
             Y_{\omega,v}(x)=P_y[b(y)\mathcal A_y(\Psi_x)](x).
$$
下标 $y$ 指对参数求平均。它仍对每个固定切向位置逐段使用同一向量模板。以 $d\lambda$ 表方向球面与起点的乘积概率。设
$$
 \begin{aligned}
  B_f(t;\omega,v)
      &=3\omega_i\mathcal R_\omega\big((P f)\,\omega\cdot
                                          Y_{\omega,v}\big)(t),\\
  \mathcal L(f)&=\iint B_f(t;\omega,v)\,dt\,d\lambda,\qquad
  Q(f)=\iint |B_f(t;\omega,v)|^2\,dt\,d\lambda,
 \end{aligned}
$$
$\mathcal R_\omega$ 为相应平面积分。因模板参数支撑有界，法向只需 $O(1/d)$ 段。对每个固定 $f$ 及其任意倍数有
$$
                    E e^{\mathcal L(f)-C s Q(f)}\le e^{C p}.         \tag{3}
$$
这是对[分段指数 (1)](interval.md#一个分段指数)再作 Jensen。切向参数可以变化，只要是同一板模板的法向平移。具体地对每一段可在切向作有限带权求积，仍关于中面反射为奇，再用有界极限。对 $f$ 先用平滑测试，再按二阶逼近。有限范数的测试可任意放大，因指数中的线性系数也可任意取。

在 (2) 的事件上，
$$
 \begin{aligned}
       \left|\mathcal L(f)-\int fY_i\right|
                         &\le C_1 m\sqrt{s d}\,\|f\|_{H^1},\\
       \sqrt{Q(f)}&\le C\left(\sum_j\|fY_j\|_{H^{-1}}^2\right)^{1/2}
                                     + C_1 m d\,\|f\|_{H^1}.        \tag{4}
 \end{aligned}
$$
先对线性项说明。保持原 $Y$，只将 $P f$ 换成 $f$ 时，平均起点后 $P$ 是法向三角卷积，差乘子至多 $C\min(1,d|\eta|)$。配 (2) 即付 $C_1\sqrt{s d}\,\|f\|_{H^1}$。再比较 $Y_{\omega,v}$ 和 $Y$。掩膜的位移付 $C d\|\nabla b\|_2\|f\|_2$。保持 $b(x)$ 后只变模板参数，线性 Taylor 项平均起点后为零，因从 $x$ 到所在段中心的位移均值为零。把这项乘着的 $P f$ 先换成 $f$ 会付 $C d^2\|f\|_{H^1}$，二阶余项同样。球面平均给 $3\int\omega_i\omega_j\,d\nu=\delta_{ij}$，得首式。

对平方项，$P f-f$ 和模板本身的改动各付 $C d\|f\|_{H^1}$。掩膜变化乘 $f$ 的二阶范数至多 $C_1 m d\|f\|_{H^1}$。事实上由平移不变的乘法算子上界，
$$
         \|f(\cdot)\nabla b(\cdot+w)\|_2\le C_1m\|f\|_{H^1}
$$
对每个 $w$ 都成立，对法向距离至多 $d$ 的平移差积分即可。这些二阶范数在固定支撑上也控制平面积分的高度二阶范数。对未改变的 $Y,f$，再由[平面积分的极坐标公式](energy.md#两个平方估计)上盖为 $\|fY\|_{\dot H^{-1}}$ 的常数倍。支撑在固定紧集内时可用非齐次范数上盖，由对偶中乘一个固定光滑截断及三维 Sobolev 得到。证 (4)。

## 先验迹

在 $H^1$ 中取任意实标准正交基 $e_j$，则逐样本有
$$
            T:=\sum_j Q(e_j)
                \le C\big(\|Y\|_{H^{-1/2}}^2+C_1 d^2\big)
                \le C_1(E+d^2).                                    \tag{5}
$$
最后一步仅用 $\|Y\|_2\le C$。为证首步，固定 $\omega,v$ 及高度 $t$。$P e_j$ 在此张面上的配对是对厚度 $d$ 平段的平均。Parseval 将各基元配对的平方和写成平面双积分，核为
$$
      J_d(r)=\frac1{d^2}\int_0^d\int_0^d
          \frac{\exp(-\sqrt{r^2+(u-v)^2})}
                       {4\pi\sqrt{r^2+(u-v)^2}}\,du\,dv ,
$$
其中 $r$ 是切向距离。此处用实 $H^1$ 的对偶核 $(1-\Delta_x)^{-1}$，只在求和后才取面。核非负，$J_d(r)\le C e^{-r}/r$，行积分有统一上界。因此 $Y_{\omega,v}-Y$ 这部分付 $C\|Y_{\omega,v}-Y\|_2^2\le C_1 d^2$，用掩膜位移及模板 Lipschitz 性。保留 $Y$ 的部分可在正二次型中分成三个实分量，$\omega_i,\omega_j$ 用绝对上界即可。

对每个分量，沿高度积分再平均方向后，三维双积分的核是 $J_d(|x-y|)/(2|x-y|)$。这是球面均匀方向上投影高度在零点的密度，亦可直接在每张面上用二维极坐标。其 Fourier 变换的绝对值至多 $C/(1+|\eta|)$。低频用可积性。高频时由径向 Fourier 公式只须估计
$$
                \int_0^\infty J_d(r)\sin(|\eta|r)\,dr .
$$
在 $[0,1/|\eta|]$ 用 $C/r$ 及正弦的一次上界，余下由 $J_d$ 递减及分部积分，同样不超过常数。故得 (5)。

## 同时选取全部测试

在前 $j$ 个基元上取系数独立、方差 $\tau^2$ 的实高斯先验 $\pi$。对 (3) 用 Fubini 和 Markov，除去概率 $e^{-c p}$ 后，$\int e^{\mathcal L(u)-Cs Q(u)}\,d\pi(u)\le e^{C' p}$。用平移 $f$ 后的同一高斯为变分测试，得到对全部前 $j$ 维测试同时成立的
$$
    \mathcal L(f)\le C' p+C s Q(f)
                    +C s\tau^2 \sum_{l\le j} Q(e_l)
                            +\frac{\|f\|_{H^1}^2}{2\tau^2}.
$$
这只用高斯平移的相对熵。将前 $j$ 项的和放大到 $T$，此时要求所有前 $j$ 维的事件随 $j$ 递减，取交仍有同一概率界。再用 $H^1$ 连续性推广到全部测试。对 $\tau^2$ 可先在 $[c p/s,C p/(s d^2)]$ 的二进网和所有掩膜上取并。由 (5) 可在看到样本后取 $\tau^2\asymp p/(s(E+d^2))$。将 $f$ 乘任意实数并优化，得
$$
             |\mathcal L(f)|
               \le C\sqrt{p s}\sqrt{Q(f)}
                          +C_1\sqrt{s(E+d^2)}\,\|f\|_{H^1}.
$$
第一项的 $C$ 可保持独立于 $C_*$，只须把 $\tau^2$ 再除以 (5) 的常数，预先扩大二进网。代入 (4)，因 $m\sqrt{s d}=s m^{21}$，证明 (1)。
