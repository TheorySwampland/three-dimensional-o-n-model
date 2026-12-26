# 有限剂量的真实带荷热磁源

**研究推导，待复核。** 采用[非齐次的局部律](medium.md#结论)及[均值和单极行列式](array.md#结论)的全套假设。$\|\cdot\|_1,\|\cdot\|_2$ 为格点计数范数，$\|q\|_1\le M$，$\sigma=\eta g^2+m$，$Z_q=(X-v_q)/\sqrt c$。$w$ 为有限支撑实站表，可变号，$m+w\ge0$。

## 有质量自由复标量

令 $A_q$ 是任一[整数串联络](../lattice/determinant.md#连接与远端回路)，绕格面角模 $2\pi$ 等于 $2\pi v_q$。记
$$
       H_{q,\sigma}=\tfrac12\nabla_{A_q}^*\nabla_{A_q}
                                  +\operatorname{diag}\sigma,
                              \qquad G_{q,\sigma}=H_{q,\sigma}^{-1}.
$$
$\nabla_{A_q}$ 是单位电荷协变格差。对 $q=0$ 取零联络。写
$$
        \mathfrak L_{q,\sigma}(w)
            =-\int_0^1\sum_x w_x G_{q,\sigma+s w}(x,x)\,ds .
$$
这是以协方差 $G_{q,\sigma}$ 的圆对称中心复高斯 $\phi$ 取 $\log E e^{-(w,|\phi|^2)}$。确实，只需在 $w$ 支撑上取有限矩阵，$H_{q,\sigma+s w}$ 严格正定给行列式对数的导数公式。

## 比较

对 $\|h\|_2\le L$ 的任意复窗，
$$
 \boxed{\begin{aligned}
   \log E_{q,m}e^{-(w,\rho^2)}
         &=\mathfrak L_{q,\sigma}(w)
                  +O_M\big(g^\delta[1+g\|w\|_1]\big),\\
   E_{q,m}e^{-(w,\rho^2)+(h,Z_q)}
         &=E_{q,m}e^{-(w,\rho^2)}
                \left[e^{(h,Ph)/2}+O_{M,L}(g^{1/16})\right] .
 \end{aligned}}                                                     \tag{1}
$$
若 $q=0$，第一式的误差可只用 $O(g^{1+\delta}\|w\|_1)$。特别允许 $\|w\|_1\le C/g$。$\delta>0$ 同[均值公式 (1)](array.md#结论)。两式还可将同一个确定的线性中心先从 $\rho^2$ 及 $|\phi|^2$ 中扣掉。

**证明。** 第二行是改权后的[全窗比较](medium.md#结论)。第一行在无荷时只需沿 $m+s w$ 积单点均值的差，每一有限支撑先在固定格距按实际律改权，沿整条线段有同一精度。具体地，[真实联合律](medium.md#真实联合律)给出有限个坐标的全部许可指数矩，线段内部求导再取两端即可，或在有限环面先作积分，再以共同单点界送极限。有荷时直接用
$$
  \frac{E_{q,m}e^{-(w,\rho^2)}}{E_{0,m}e^{-(w,\rho^2)}}
       =\frac{z_{m+w}(q)}{z_m(q)} .
$$
完全相同的 Maxwell 因子消去。由实际行列式近似，右端对数为
$\mathcal D_\sigma(q)-\mathcal D_{\sigma+w}(q)+O_M(g^\delta)$。
对[算子中的路径权](array.md#结论)求一次站势导数，沿闭路将被标记的那次访问移到起点，得
$$
       \partial_{\sigma_x}\mathcal D_\sigma(q)
                      = G_{q,\sigma}(x,x)-G_{0,\sigma}(x,x).
$$
只用固定层的统一质量下界，逐长度求导可取绝对值求和。于是两项正给第一行。

## 小复源及混合矩

令 $w_1,\ldots,w_l$ 满足 $\|w_i\|_1\le L/g$，另有
$$
          m\ge\sum_i |w_i|,\qquad
          \sum_{x,y}\Omega_x G_{0,\sigma}(x,y)^2\Omega_y\le L,
                              \qquad\Omega=\sum_i|w_i|.           \tag{2}
$$
取 $w=\sum_i z_i w_i$，$|\Re z_i|\le r$，$r>0$ 充分小，只依赖 $L$。若每份热读数都以 $G_{q,\sigma}(x,x)$ 为共同加法中心，则实际热磁母函数与独立的自由复标量、横向磁高斯的对应母函数相差 $o(1)$，在此开管域内各紧集一致，含任意固定阶混合导数。允许任意固定组二范数一致有界的磁通读数。这里只比较同一列中两种可能都随参数变化的函数。

确实 $\left|G_{q,\sigma}(x,y)\right|\le G_{0,\sigma}(x,y)$，由游走表示去相位。故
$\|G_{q,\sigma}^{1/2}\Omega G_{q,\sigma}^{1/2}\|_{\rm HS}\le\sqrt L$。
在实部小于 $r$ 的区域，中心化的自由高斯母函数在实参数上一致有界，因其对数行列式从二次项开始求和，$r$ 可取到使算子范数小于 $1/2$。复参数取模只用实部。真实的同一紧集上界由 (1) 得到。两份母函数之差是正常族，沿实热源由 (1) 趋于零，因而按逐变量唯一性和 Cauchy 导出结论。有符号热测试只需一小段正负改权余量，在实际参数下可调整预留的 $\eta$。

当 $\sigma_x\ge c'\mu^2,\ \mu\gtrsim g,\ \mu\to0$，$w_i$ 振幅 $O(\mu^2)$、支撑格点数 $O(\mu^{-3})$ 时，(2) 的平方和自动有界。由支配的常质量逆核每行平方和至多 $C/\mu$ 即可，后一项为普通 Fourier 积分。由此可取[质量单位的连续热磁窗](torch.md)。
