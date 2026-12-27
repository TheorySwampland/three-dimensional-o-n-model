# 两端相对费用的球面频率

**分析定理，研究推导待复核。** 将[临界压强的二次响应](response.md#结论)用于两枚相反磁荷。这里可算出完整球面谐波及时间频率，包括同一时间的局部项。再以[实偏置下的真协方差](moderate.md#直接读两份原流协方差)说明哪些含有限剂量的实验能读取这份响应。

## 圆柱坐标

在时间轴上放 $a=(d/2,0),c=(-d/2,0)$，散度为 $b(\delta_a-\delta_c)$，$b\ne0$。用
$$
      y=d\,\frac{x-c}{|x-c|^2}-e_0,\qquad
           \tau=\log|y|,\qquad \omega=y/|y|,
$$
则 $\tau=\log(|x-a|/|x-c|)$。原来 $x_0>0$ 对应 $\tau<0$，原时间反射将 $\tau$ 变为 $-\tau$ 而不动 $\omega$。将 $e^{-2\tau}dy^2=d\tau^2+d\omega^2$ 作圆柱度量。按向量密度和一形式读数，三半次场能与三次对偶能均共形不变。由[轴上场 (2)](matrix.md#坐标和正核)，零窗最优场、对偶梯度和响应张量为
$$
     v_0=\frac b{4\pi}\partial_\tau,\quad Z_0=h\,d\tau,\quad
       h=\operatorname{sgn}(b)\sqrt{\frac{|b|}{12\pi c_*}},\qquad
     W=\gamma(\mathbf1+d\tau\otimes d\tau),\quad
                            \gamma=3c_*|h| .
$$
以下均用圆柱体积 $d\tau\,d\omega$，$d\omega$ 为面积，$\int d\omega=4\pi$。

欧氏 Schwartz 窗在两端指数衰减，允许穿过荷点。在圆柱上的紧支光滑窗若避开原图无穷远对应的一个点，则可直接用作实际窗。计算投影时，梯度闭包可用全部柱上紧支光滑标量的梯度。确实任一欧氏紧支光滑势在两端趋于各自常数，梯度指数衰减，在长 $R$ 的柱段上将常数降至零只付 $O(R^{-1})$ 的二次和 $O(R^{-2})$ 的三次费用。反向在原图无穷远所对应的孤点附近用半径 $r^2$ 到 $r$ 的对数切口，梯度的三次积分为 $O(|\log r|^{-2})$，二次积分趋零，故不改闭包。这也适用于[端部对偶空间](../current/end.md#消去梯度)。

## 二次型

取实球面标准正交基 $Y_{\ell j}$，$\lambda_\ell=\ell(\ell+1)$。写
$$
   F=\sum_{\ell,j}
      [ f_{\ell j}(\tau)Y_{\ell j}d\tau
         +u_{\ell j}(\tau)d_\omega Y_{\ell j}
                 +w_{\ell j}(\tau)*_{S^2}d_\omega Y_{\ell j}],
        \qquad q_{\ell j}=f_{\ell j}-u'_{\ell j}.
$$
$\ell=0$ 缺后两项。用时间 Fourier 变换 $\widehat f(\nu)=\int e^{-i\nu\tau}f(\tau)d\tau$。则
$$
 \boxed{\quad
     \mathcal C(F,F)=\gamma\sum_{\ell\ge1,j}\int
           \left[
               \frac{2\lambda_\ell}{2\nu^2+\lambda_\ell}
                                           |\widehat q_{\ell j}|^2
                           +\lambda_\ell|\widehat w_{\ell j}|^2
           \right]\frac{d\nu}{2\pi}.
             \quad}                                                \tag{1}
$$
对复窗取 Hermitian 延拓。梯度为零方向，$\ell=0$ 槽因总穿量固定无额外波动。证明用[最小投影式 (1)](response.md#结论)。球面 Hodge 分解使不同模式正交，每个 $\ell\ge1$ 槽在 Fourier 侧对一个复数 $p$ 极小化
$$
                 2|\widehat f+i\nu p|^2
                    +\lambda_\ell|\widehat u+p|^2
                              +\lambda_\ell|\widehat w|^2 .
$$
直接完成平方给出 (1)。得到的投影梯度在 $L^2$，由时间频率截断、有限个球面模式和光滑逼近可落在指定闭包内。$\ell=0$ 槽在所有 $\nu\ne0$ 点都可消，零频为零测集。

令 $\Omega_\ell=\sqrt{\lambda_\ell/2}$，则 $q$ 的时间核为
$$
                     \gamma\,\Omega_\ell e^{-\Omega_\ell|\tau-\tau'|}.
$$
$w$ 的时间核为 $\gamma\lambda_\ell\delta(\tau-\tau')$，在互离时间窗上消失。$q$ 含一阶导数，若将导数移到核上，也必须保留由此产生的接触项。球面半径取一，频率中的系数为 $1/\sqrt2$。

## 反射配对

令 $\Theta F$ 在反射时将 $d\tau$ 项系数取共轭，球面项反号共轭，时间变量取反。以 $\mathcal C_{\rm bil}$ 表 (1) 的复双线性延拓。若 $F,G$ 支在 $\tau<0$，则
$$
 \boxed{\quad
   \mathcal C_{\rm bil}(\Theta F,G)=
            \gamma\sum_{\ell\ge1,j}\Omega_\ell
                    \overline{L_{\ell j}(F)} L_{\ell j}(G),\qquad
    L_{\ell j}(F)=\int_{-\infty}^0
                           e^{\Omega_\ell\tau}q_{\ell j}(\tau)\,d\tau .
    \quad}                                                         \tag{2}
$$
这是对各个球面频率的正平方。若只重构这份二次型的反射空间，每个模式有一条一维方向，时间向内平移 $u>0$ 的作用是乘 $e^{-\Omega_\ell u}$。各方向都可用紧支在 $\tau<0$ 的纵向窗取到。故一阶空间恰为这些一维空间的直和。只用对偶梯度投影或对每个模积分，均无需把纯接触项赋给某个传播态。

按[真流平均响应 (2)](moderate.md#直接读两份原流协方差)，实窗版本的 (1)–(2) 可由两模型的实际倾斜协方差在小区间上积分后取得。复窗用实虚两部极化。所给频率是这份临界响应核的频率，目前不能仅从剂量平均认定为原零剂量点对上全部传播谱。
