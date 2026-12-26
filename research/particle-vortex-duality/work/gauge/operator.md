# 大正质量首项在整个单位球上一致

**研究推导，待复核。** 取[全长度生成泛函](law.md)的物理参数、反项和真空。$Y=J/c_e$，$R$ 为[互补物质场](../diagonal/matter.md#横向场)，$\alpha=e^2/\sqrt t$。所有外源均在动能归一的横向 $L^2$ 空间中，物理质量平方增量 $t\to+\infty$，每个 $t$ 先取热力学和连续极限。定义
$$
  d_t(h)=\alpha\int_{\mathbb R^3}
          \frac{\Pi_1(|p|^2/t)}{|p|^2/t}
                   |\widehat h_T(p)|^2\,\frac{d^3p}{(2\pi)^3},
             \qquad c(h)=\|P_T h\|^2 .
$$
$\Pi_1$ 见[有质量极化](screening.md#极化与全窗极限)。对复窗按双线性延拓，不取 Hermitian 平方。

## 结论

对每个固定 $M<\infty$，有
$$
 \boxed{\qquad
 \begin{aligned}
  \sup_{\|h\|_2\le M}\left|\mathbb E e^{Y(h)}
                            -e^{(c(h)-d_t(h))/2}\right|&=o(\alpha),\\
  \sup_{\|h\|_2\le M}\left|\mathbb E e^{R(h)}
                            -e^{d_t(h)/2}\right|&=o(\alpha).
 \end{aligned}
 \qquad}                                                           \tag{1}
$$
包括全部复窗，允许窗口、方向、尺度及形状一起随 $t$ 变化。任意固定阶的 Fréchet 导数按多线性算子范数有同一误差。因而在全部周期候选、单侧真空及同质量混合中，每个 $n\ge3$ 都有
$$
      \sup_{\|h_i\|_2\le1}
          |\operatorname{cum}(Y(h_1),\ldots,Y(h_n))|=o(\alpha)
$$
及同样的 $R$ 公式。这是绝对误差；在很高动量上首个非高斯系数仍以[缩短窗的公式](screening.md#磁通的各次项)更精确。没有把 $o(\alpha)$ 提高成 $O(\alpha^2)$。

## 只需控制正实指数余项

对实窗 $\|h\|\le1$，由[全动量的留数公式](../convex/residue.md#结论)和[周期候选的夹逼](unique.md#两份单侧律与折点)，
$$
                \mathbb E R(h)^2=d_t(h)+o(\alpha)                   \tag{2}
$$
一致成立。令 $\mathcal F_s(x)=x^2(\cosh(sx)-1)$，固定 $s>0$。以下证明
$$
                      \sup_{\|h\|\le1}
                        \mathbb E\mathcal F_s(R(h))=o(\alpha).      \tag{3}
$$
先在压强可微点证明。此时可以选取[带孔正分解](../current/patch.md#非负分解与另外两枚标记)所需的全部可除条件，因[可微点唯一性](unique.md#结论)。取固定大数 $R_0>1$，及 $0<\delta<1$。将外窗按 $|p|$ 分到
$$
    |p|>R_0\sqrt t,\qquad
    \delta\sqrt t\le |p|\le R_0\sqrt t,\qquad
                     |p|<\delta\sqrt t .
$$
高频部分由[中心高动量界](ultraviolet.md#结论)和质量比较有 $\mathbb E R(h_{>})^2\le C\alpha/R_0$。再用[平方可积单位球上的指数矩 (1)](square.md#结论)，以 Cauchy–Schwarz 得
$$
         \mathbb E\mathcal F_s(R(h_{>}))\le C_s\alpha/\sqrt{R_0}.
                                                                    \tag{4}
$$
其余两部分各写成至多三枚 $\operatorname{curl}(b e_i)$，用 Fourier 势 $i p\times\widehat h/|p|^2$ 的相应分量，纵向删去。各 $b$ 满足 $\|\nabla b\|\le1$ 且频率支撑仍在相应带内。可先限制为在开环带内有光滑紧支 Fourier 变换的实窗，避开原点。待证明的估计独立于支撑离零的距离和所有高阶半范数，故每个固定 $t$ 都可再取二阶范数极限。

## 变分方向与分部积分

取 $t=2Be^2/a$，$a=d5^{-h_0}$，$g=e\sqrt a$，$m=\sqrt{2B}g=a\sqrt t$，按[频带上界](band.md)在任意充分大的固定紧段 $B\in[B_*,5B_*]$ 工作。取体积、细层、高度的上极限后再令 $B_*$ 大，每个大 $t$ 都有相应的 $h_0,B$。测试及 $t$ 在前两次极限中固定。记 $\phi_x=a^{1/2} b(ax)$ 并在有限环面上周期化。格频率在所给物理频带乘 $a$ 后的范围，无折回。以下记号中，体积趋于无穷即消失的量可省略，因对每个固定测试和 $t$ 可取任意大容许体积。由格 Parseval，
$$
               \|D\phi\|\le1,\qquad
           \|\nabla^2\phi\|\le C R_0 m,
$$
其中 $D$ 表外差分。低频时右端可取 $C\delta m$，中间频带另有 $\|\phi\|\le C/(\delta m)$。实流测试记 $h=\operatorname{curl}(b e_i)$。

选下面各节的确定键表 $w^0$ 及随机压平或截去的表 $w$，后者仅支在可变键上。写
$$
          v^0=D w^0,\qquad \kappa=\|v^0\|^2,\qquad
          O=(X_{h_0},v^0),\qquad q=(Dw,v^0).
$$
在 $U\mapsto U e^{i\tau g w}$ 上取包含两个角乘子的完整边缘负对数的一、二阶导数 $D_w,H_w$。有 $\partial O=q,\ \partial q=0$。下文两份选择均满足
$$
 \begin{gathered}
      \kappa\le C,\qquad
      \|q-\kappa\|_{L^2}=o_{\rm pow}(1),\\
      O\ \text{在两次格点极限后读作 }Y(h_*),\qquad
         \|h_*\mp h\|\le C_{R_0}m,\qquad
          |\kappa-c(h_*)|\le C_{R_0}m^2 .                           \tag{5}
 \end{gathered}
$$
$o_{\rm pow}(1)$ 小于 $g$ 任意固定幂。末项由[纯角核和模板的二阶比较](defect.md#真实方差和粗面模板)在 $\|\nabla v^0\|\le C_{R_0}m$ 时成立。这些换算亦用于周期化的快速衰减测试，固定 $t$ 后其尾在格二阶范数中趋零，真面上界允许先截至有限支再恢复。注意 $m^2=o_{B_*}(\alpha)$。

设有某个 $\varepsilon$ 使
$$
     \sup_P \mathbb E P\,[H_w-\kappa-d_t(h)]
                 \le \alpha(\varepsilon+o_{B_*}(1)) .              \tag{6}
$$
这里 $P$ 是[频带上界](field.md#结论)中的 $0\le P\le1$ 外权。因为 $H_w$ 本身已由外部可读，(6) 控制正部期望。另一方面由 (2)、(5) 与 $d_t\preceq C\alpha I$，
$$
         \mathbb E O^2=\kappa-d_t(h)+o_{B_*}(\alpha).
$$
由[两次分部积分](../current/patch.md#两次分部积分)得
$$
 \begin{aligned}
   0\le\mathbb E(D_w-O)^2
         &=\mathbb E(H_w-\kappa-d_t(h))+o_{B_*}(\alpha).
 \end{aligned}
$$
故绝对误差也至多 $2\alpha\varepsilon+o_{B_*}(\alpha)$。再用[特征函数的二次恒等式 (5)](law.md#一份长波试验的二次分部积分)，在该式取 $c=c(h_*)$，由 (5) 误差仅为 $o_{B_*}(\alpha)$。得
$$
 \left|\mathbb E R(h_*)^2\cosh(sR(h_*))
                    -d_t(h)\,\mathbb E e^{sR(h_*)}\right|
                 \le C_s\alpha(\varepsilon+o_{B_*}(1)).
$$
由 (2) 和次高斯界，实矩母函数一致趋一。结合 $s=0$ 及 $\mathcal F_s$ 的凸性，且 $R(h_*\mp h)$ 次高斯参数 $O_{R_0}(m)$，即有
$$
     \mathbb E\mathcal F_s(R(h))
                      \le C_s\alpha(\varepsilon+o_{B_*}(1)).        \tag{7}
$$
下文取的 $\varepsilon$ 可依赖 $R_0,\delta$ 及固定试探频率 $\eta$，小量也允许先固定这些数。

## 中间频带

取 $w^0=\phi e_i$，$w=\mathbf1_{\mathcal I} w^0$。由[单键失败率](../current/patch.md#非负分解与另外两枚标记)，对每个固定 $k\ge2$，
$$
        \sum_b\|w_b-w_b^0\|_{L^k}^2
                    \le o_{\rm pow}(1)\|\phi\|^2=o_{\rm pow}(1).
$$
所以 $q$ 满足 (5)，而 $h_*$ 的逼近是[带限模板换算 (8)](square.md#分离高频和低频)，格差误差 $O(aR_0\sqrt t)$。纯角二次项的平均绝对误差由[纯角比较](../convex/response.md#纯角项的局部面界)及 $\|\nabla v^0\|\le C R_0m$ 界为 $O_{R_0}(m^2)+o_{B_*}(\alpha)$。两种角乘子的二阶误差用[逐面与逐块积分](../current/patch.md#两种角乘子)，先估 $\sum_p\|(Dw)_p\|_{L^4}^2\le C$ 再按每项的高幂尾求和。孔相位积分给额外的负方差，直接舍弃。因此
$$
             \mathbb E P(H_w-\kappa)
                       \le g^2 k_P(e_i\phi)+o_{B_*}(\alpha).
$$
用[频带公式 (1)](band.md#结论)。其主项乘 $g^2$ 后恰为 $(\mathbb E P)d_t(h)$，因为体积趋于无穷后
$$
     g^2m\sum_q \Pi_1(|q|^2/m^2)|P_{q^\perp}e_i|^2|\widehat\phi(q)|^2
       \ \longrightarrow\
     \frac{g^2m}{a^2}\int
      \Pi_1(|p|^2/t)|P_{p^\perp}e_i|^2|\widehat b(p)|^2
                                      \frac{d^3p}{(2\pi)^3},
$$
而 $g^2m/a^2=\alpha t$。剩余上界至多
$C_{R_0}g^4\|\phi\|^2/m+o_{B_*}(\alpha)$。由 $\|\phi\|\le C/(\delta m)$，(6) 在此带可取
$$
                         \varepsilon=C_{R_0}/(B_*\delta^2).         \tag{8}
$$

## 低频带

此时 $\|\phi\|$ 不宜使用。取 $\chi_0=D\phi$，$u$ 为[压平梯度](band.md#梯度的零频比较)，$F_x=x_i$ 在环面中心半径 $n/8$ 内，外乘放大至环面尺度的光滑截断，在半径 $n/4$ 外为零。取
$$
                       w^0=F\chi_0,\qquad w=Fu.
$$
因为梯度闭，$Dw$ 中只读 $F$ 的一次差。按[逐方向的二阶求和 (8)](band.md#梯度的零频比较)，
$$
     \sum_p\|(Dw-v^0)_p\|_{L^k}^2=o_{\rm pow}(1),\qquad
           \sum_p\|(Dw)_p\|_{L^k}^2\le C_k\qquad(k\ge2).
$$
体积趋于无穷时截断区域中的 $\chi_0$ 二阶范数趋零。内域 $D(FD\phi)$ 等于 $-D(\phi e_i)$ 在 $i$ 方向一格平移后的值，故
$$
             \kappa=\sum_{j\ne i}\|\chi_{0,j}\|^2+o_{\rm vol}(1).
$$
用相同的带限模板估计，$h_*$ 逼近 $-h$，得 (5)。纯角比较和两种乘子仍用上一节的界。

在[孔相位 Ward 等式](../convex/phase.md#共同相位积分后的-ward-等式)中，额外的相位协方差乘以 $(F_x-F_y)^2$，只付 $o_{\rm pow}(1)$。具体地，按[带权相位求和 (3)](../current/mixing.md#几何和假设)，对两键的乘积 $u_b u_{b'}$ 先除以其各自四次矩范数的乘积，零时略过。所得权的二阶矩范数至多一。故绝对平均至多
$$
      C_jg^j\sum_{b,b'}d(b,b')^2 e^{-c d_\square(b,b')}
                    \|u_b\|_{L^4}\|u_{b'}\|_{L^4}=o_{\rm pow}(1)
$$
对任意所需的高幂取足够大的 $j$。盒距离指数核只损失 $O((d/a)^5)$，$\sum_b\|u_b\|_{L^4}^2\le C$。因此由[零频与正频的比较 (3)](band.md#结论)，取 $p$ 为最接近 $\eta m$ 的周期频率，$0<\eta<c_0$ 固定，
$$
    \mathbb E P(H_w-\kappa)
       \le \frac{g^2}{p^2} k_P(e^{ipF}\chi_0)
                    +C\alpha\eta^2+o_{B_*}(\alpha).
$$
固定 $t$ 送体积，可用 $x_i$ 换掉指数中的 $F$，因 $\chi_0$ 的二阶尾趋零且[固定相位逐键尾](../convex/phase.md#固定相位的导数)给与体积无关的算子界。用[调制梯度 (2)](band.md#结论)得
$$
       \alpha^{-1}\mathbb E P(H_w-\kappa)
           \le(\mathbb E P)\kappa\,\Pi_1(\eta^2)/\eta^2
              +C\left(\eta^2+\frac{\delta}{\eta^2}
                                  +\frac1{B_*\eta^2}\right)+o_{B_*}(1).
$$
而 $d_t(h)=\alpha[c(h)/(24\pi)+O(\delta^2)]$，$\Pi_1(\eta^2)/\eta^2=1/(24\pi)+O(\eta^2)$，且 $\kappa-c(h)=o_{B_*}(1)$。故 (6) 可取
$$
         \varepsilon=C(\eta^2+\delta/\eta^2+1/(B_*\eta^2)).         \tag{9}
$$
式中无最低频率的倒数。

## 组合与解析源

先对可微点真空的实窗。按 $\mathcal F_s$ 的凸性，至多七份窗之和可用每份窗乘七后分别求平均。结合 (4)、(7)–(9)，除以 $\alpha$，依次令 $t\to\infty$、$B_*\to\infty$、$\delta\downarrow0$、$\eta\downarrow0$、$R_0\to\infty$，得到 (3)。这里每次有限格体积可在固定窗后取，估计主常数从未使用其频率支撑离原点的正距离或光滑性半范数。逼近到整个二阶单位球，固定 $t$ 的次高斯连续性即可。

由 (2)–(3) 得实矩母函数 $1+s^2d_t(h)/2+o_s(\alpha)$。按[折点两端及夹逼](law.md#其余长度与参数顺序)传给所有所列候选，包括每个 $t$ 上任选概率混合，误差仍一致。对复窗实虚部用[四次余项的估计](law.md#复源与全部固定阶矩)，得第二行 (1)。第一行由精确互补式。最后每个固定阶取若干个单位复方向，逐参数用半径一的 Cauchy 公式，右边只需把球半径扩大该阶数。这同时给出有界多线性导数及相同的算子误差。
