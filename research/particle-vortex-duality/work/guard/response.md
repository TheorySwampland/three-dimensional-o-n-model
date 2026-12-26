# 每个正频率和两个零频系数的严格质量增量

**研究定理，推导待复核。** 固定[原 GG 全轴质量处方](../current/coulomb.md#结论)，物理电荷 $e$ 固定，局部估计按[一步公式的选参顺序](../gauge/step.md)预留充分大的窗口常数。只用[单侧真空](../current/unique.md#结论)。本页加强[几乎每个动量的严格响应](../current/response.md)，利用[小热窗和磁通波的配对](contact.md)。下文 $p$ 表动量长度，$f_t(p^2)$ 用动能归一，单位磁通 $J=c_eY$，$c_e=e/(2\pi)$。

## 结论

对任意紧质量段 $I$、$0<P<\infty$，存在 $c>0$、$b<\infty$、$b>0$，对**每个** $0<p\le P$ 及 $s<t$ 于 $I$ 有
$$
 \boxed{\quad
    f_{t-}(p^2)-f_{s+}(p^2)
       \ \ge\ c\int_s^t (p+f_u(p^2))^2
           \min\left\{1,
                    \left(\frac{p+f_u(p^2)}{\sqrt{f_u(p^2)}}\right)^b
                \right\}\,du .
 \quad}                                                             \tag{1}
$$
积分内只在压强可微点取值即可。各正动量上质量导数几乎处处有相应下界，任意正动量紧段上的质量曲线有共同的严格斜率下界。没有排除跳跃。

对[两个零频系数](../current/coulomb.md#两个有限的质量边界)
$$
       w_{t\pm}=\rho_{t\pm}(\{0\}),\qquad
       \chi_{t\pm}=c_e^2\int M^{-2}\,d\rho_{t\pm}(M)
$$
有
$$
 \boxed{\begin{aligned}
    w_{t-}-w_{s+}&\ge c\int_s^t w_u^{\,2+b/2}\,du ,\\
    \chi_{t-}-\chi_{s+}
        &\ge c'\int_s^t (1+\chi_u)^{-b/2}\,du
                                          &&(\chi_{s+}<\infty).
 \end{aligned}}                                                     \tag{2}
$$
第二行若 $\chi_{t-}=\infty$ 按扩展值理解。特别地，$w$ 在正响应半轴内部严格递增，$\chi$ 在有限系数半轴内部严格递增，均在相应开区间的每个紧段上有严格正的统一下斜率。常数可随质量段变化，未在临界处固定。若 $t_{\rm fin}<t_{\rm C}$，$w$ 与 $\chi$ 在中间开区间仍分别是零和无穷，(1) 在该段的每枚正动量上仍有内容。

## 从一个混合读数到整块响应

对于非负热窗 $F$ 记
$$
    A_t(H,G;F)=-\frac1{2e}\operatorname{Cov}_t
                                    (\overline{Y(H)}Y(G),T(F)).
$$
它在两个磁通槽上半正定，对 $F$ 正线性。用
$K_t(H)=\lim_{Q\uparrow\mathbb R^3} A_t(H,H;\mathbf1_Q)$，允许无穷。由[热方向的正测度](../gauge/thermal.md#导数作为正测度)和[共同单侧比较](../current/response.md#同时比较所有区间)，
$$
       Q_{t-}(H)-Q_{s+}(H)\ge\int_s^t K_u(H)\,du,\qquad
                   Q_t(H)=\mathbb E_t |Y(H)|^2 .                   \tag{3}
$$
此处按一枚固定实或复 $L^2$ 窗使用，没有对零测频率取值。对给定 $t$，局部增量 $F\mapsto A_t(H,H;F)$ 是正 Radon 测度，故由平移有
$$
           \int_{\mathbb R^3} A_t(\tau_y H,\tau_y H;F)\,dy
                        = K_t(H)\int F .
$$
取 $H_L(x)=u_0 e^{ip x_3}\eta(x/L)$，$u_0=e_1$，$\eta$ 如[波的定义 (2)](wave.md#归一与局部估计)。再记 $G_L$ 为将 $\eta$ 换成 $\zeta=\eta*\eta$ 的窗。则
$$
             G_L=L^{-3}\int e^{ip y_3}\eta(y/L)\tau_y H_L\,dy
$$
取 $\tau_y H(x)=H(x-y)$。用 $I$ 代表固定 $h$ 抽取的[局部磁通读数](contact.md#结论)对应的向量窗，$F=F_{a,z}$ 为同页非负热窗。两次 Cauchy 得
$$
           |A_t(G_L,I;F)|^2
             \le L^{-3} K_t(H_L)\, A_t(I,I;F)\int F
             \le C a^5 L^{-3}K_t(H_L).                            \tag{4}
$$
末步因为 $\int F=a^3$、$I$ 的四阶矩一致有界，且 $\|T(F)\|_2\le C a^2$，见[短距热场](../gauge/wick.md#结论)。内积中的 $I$ 在配对时可以依赖 $p,t,h$，右侧的 $H_L$ 与 $I$ 和 $h$ 无关。这样避免了逐个温度选择的辅助层是否可测的问题。

## 两个相位的检验

写 $f=f_t(p^2)$，$A=p+f$。在[相远小热窗公式 (1)](contact.md#结论)取 $N_0=e_3$，粗键方向 $j=2$。余弦部分的括号为 $f/(8\pi^2)$，正弦部分为 $p(1-f)/(2\pi e^2)$。两项分居复配对的实、虚部，由[紧段上的谱比较 (1)](wave.md#归一与局部估计)，模长之和至少 $c A$。先选固定的 $h_0$ 足够大，令 $h\ge h_0$ 且
$$
                D g^\delta \sqrt f \le c_1 A,\qquad
                         D=\lceil C_*\ell_h\rceil ,
$$
其中 $c_1>0$ 充分小。于是
$$
        \liminf_L |A_t(G_L,I;F)|
                   \ge c_2 a^{7/2}g^2 A/D .
$$
若两份波分别取聚列，只需对其中首项较大的一份取其 $I$，因为单个实部或虚部已给同样的下界。联立 (4)，有
$$
              \liminf_L L^{-3}K_t(H_L)
                            \ge c_3\,a^4 A^2/D^2 .                 \tag{5}
$$
令 $h$ 是满足 $g_h^{\delta/2}\le c_4\min(1,A/\sqrt f)$ 的首个 $h\ge h_0$，取 $c_4$ 足够小即有上面的吸收条件。因 $g_h=e\sqrt{a_h}$ 按常比下降，(5) 右侧至少为
$c_5 A^2\min(1,A/\sqrt f)^b$
某个固定有限的 $b>0$。$p^2$ 很小且 $f$ 与 $p^2$ 同阶时不需要让 $a$ 随 $p$ 变小。

## 两次取限

固定 $p>0$，将 (3) 用于 $H_L$，除以 $L^3$ 后送 $L\to\infty$。左边按[旋转谱公式](../gauge/spectrum.md#从法向读数取零横动量)收敛到所给的正频率增量，右边用 Fatou 和 (5)。这是 (1)，不需在各个动量上选择一个共同的温度可微集。

取 $P=1$，在 (1) 令 $p\downarrow0$，由 $f_t(p^2)\downarrow w_t$ 和 Fatou 得 (2) 第一行。若先将 (1) 除以 $p^2$ 乘 $c_e^2$，左端按 $c_e^2 f_t(p^2)/p^2\uparrow\chi_t$ 取极限，右侧的被积函数在 $\chi_u<\infty$ 时下极限至少 $c'(1+\chi_u)^{-b/2}$。再次 Fatou 得第二行。这里点明 $\chi_{s+}<\infty$ 以免取两个无穷的差。在两个开区间内用单调性及[有限边界](../current/coulomb.md#两个有限的质量边界)即可取共同下斜率。上述比较未把两条边界识别成同一个点，也未把无隙谱的正质量部分反演为有序测度。
