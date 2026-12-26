# 一个固定物理质量半轴上的 Coulomb 响应

**研究推导，待复核。** 采用 GG 的[原闭 Villain 作用和共同中心](../gauge/unique.md)，含一份单位电荷复标量、四次势和实际 Maxwell 项。$\kappa>0$，$d,e>0$ 按原处方取充分小的固定值。$t$ 是在每层细格作用中增加 $\tfrac12t\epsilon^2\sum_x\rho_x^2$ 的物理质量平方平移。先逐层取偶周期热力学聚点，再取 $\epsilon=d5^{-N}\to0$，允许趋零的质量误差。$Y$ 用动能归一，单位磁通为 $J=c_eY$，$c_e=e/(2\pi)$。

## 结论

写 $\mathbb P_{t-},\mathbb P_{t+}$ 为[左右单侧真空](../gauge/unique.md#两份单侧律与折点)，在压强可微点是同一份律。记 $Q_\mathbb P(h)=\mathbb E_\mathbb P Y(h)^2$。单侧真空有[质量谱](../gauge/spectrum.md#从法向读数取零横动量)
$$
     \Sigma_{t\pm}(p)=\Pi_T(p) f_{t\pm}(|p|^2),\qquad
       f_{t\pm}(s)=\int_{[0,\infty)} \frac{s}{s+M^2}\,d\rho_{t\pm}(M),
       \qquad w_{t\pm}=\rho_{t\pm}(\{0\}) .
$$
则存在一个**有限物理质量** $t_0$ 使
$$
 \boxed{\qquad
         0<w_{t-}\le w_{t+}<1\quad(t>t_0),\qquad
                       \lim_{t\to+\infty}w_{t-}=1 .
        \qquad}                                                     \tag{1}
$$
下文把存在正的零质量 Maxwell 原子称为单侧真空的 Coulomb 响应。对每个 $t$ 处的任意周期连续聚点 $\mathbb P$，包括可能的折点内部态，有
$$
       w_{t-}\|P_T h\|_2^2
                  \le Q_\mathbb P(h)\le\|P_T h\|_2^2
                   \qquad(h\in L^2).                               \tag{2}
$$
特别对 $t>t_0$，每个非零横向窗都在全部长度保留一份同样的正下界。

对任意 $t\to+\infty$ 及任意长度 $0<L=L(t)<\infty$，均有
$$
      L^{-3/2}Y_t\big(h(\cdot/L)\big)\ \Longrightarrow\ W(P_T h)
                                                                      \tag{3}
$$
于任意固定有限组 $L^2$ 窗，含各阶矩和有限组复源在紧集的一致收敛。$W$ 为三分量标准白噪声。对**固定** $t>t_0$，先取某一单侧真空，再令 $L\to\infty$，任一联合聚点为
$$
              \sqrt V\,W(P_T h),\qquad
        0\le V\le1,\qquad \mathbb E V=w_{t\pm}>0,                    \tag{4}
$$
$W$ 与 $V$ 独立，整份场共用一个 $V$。进一步在[原真空的旋转不等式](boost.md)中证明 $V=w_{t\pm}$ 几乎处处。单流谱底为零，单位磁通的逆质量平方矩为无穷。离点法向二点满足
$$
        \lim_{R\to\infty}2\pi R^3 D^J_{ii}(R e_i)=c_e^2 w_{t\pm}>0 .
                                                                      \tag{5}
$$
这一检验不含接触项。

## 先给定质量再送长度

固定任意充分大 $B$，令 $a=d5^{-h}$、$t_h=2Be^2/a$。对每个充分大的 $h$，取一份由[任意长波估计 (1)](patch.md#结论)的容许有限环面给出的周期连续聚点 $\mathbb P_h$。只需存在一份。每层可沿共同容许的整数倍边长取极限，再沿细格距抽取。取该页的一枚 $k=\operatorname{curl}(f e_i)\ne0$，$k_L=L^{-3/2}k(\cdot/L)$。有
$$
     \inf_{L\ge1}Q_{\mathbb P_h}(k_L)
          \ \ge\ \frac{\|k\|_2^4}{\|k\|_2^2+C_f/B}-\delta_{B,h},
              \qquad \lim_{h\to\infty}\delta_{B,h}=0 .               \tag{6}
$$
确实，固定 $h,L$，粗面线性表 $(X_h,v^0)$ 在两次极限中的窗是[帐篷模板](../diagonal/projection.md#两次极限)的合成，见[横向窗换算](photon.md#从粗面读一个横向窗)。该窗与 $k_L$ 的 $L^2$ 差至多 $C_f a/L$，对任一周期候选由方差上界支付。又由[纯角能量 (8)](heavy.md#纯角能量的长波归一)，
$$
       (w^0,H_s w^0)=\|v^0\|_2^2+O_f((a/L)^2)
                    =\|k\|_2^2+O_f(a/L)
$$
对所有 $s=5^{N-h}$ 成立。用有限层估计，其余误差也一致，得 (6)。每次只把一个固定尺度的读数传入极限。也可以先取所有有理 $L\ge1$ 再按 $L^2$ 连续性补齐。

若 $t>t_h$，在两者间取一个压强可微点，由[有序质量比较](../gauge/unique.md#可微点的比较)知
$$
        Q_{t-}(k_L)\ \ge\ Q_{\mathbb P_h}(k_L)
                          \qquad(L\ge1).
$$
此处允许两个质量的有限体积实现不同。在左侧真空中用[长波谱公式 (6)](../gauge/spectrum.md#两个随质量单调的量)，送 $L\to\infty$，得
$$
    w_{t-}\ \ge\
                \frac{\|k\|_2^2}{\|k\|_2^2+C_f/B}
                            -\frac{\delta_{B,h}}{\|k\|_2^2}
                    \qquad (t>t_h).                                \tag{7}
$$
先固定一次 $B,h$ 使右侧严格正，便可取 $t_0=t_h$。再对每个固定 $B$ 取 $h\to\infty$，最后令 $B\to\infty$，得极限一。对每个有限 $t$，若 $w_{t+}=1$ 则该真空每窗都已取到 Maxwell 方差上界，与[逐窗严格响应](strict.md#结论)矛盾。也可直接用[严格正的高质量谱尾](../gauge/polarization.md#谱重)。故 (1) 全部成立。

任意周期聚点的二点夹在左右单侧真空之间，单侧谱乘子又处处不小于相应零原子，得 (2)。结合[磁通和物质流互补式](../diagonal/matter.md#横向场)，$Y$ 的特征函数为 Maxwell 值乘一个互补窗 $R$ 的实指数矩，$\mathbb E R^2=\|P_T h\|_2^2-Q_\mathbb P(h)$。在 (3) 的归一化下这份亏损一致趋零，两个场的次高斯界一致，故由[全律论证](photon.md#从二点到全律)得 (3)。(4) 用[零质量缩放分类](../gauge/maxwell.md#结论)，(5) 用[离点谱公式 (5)](../gauge/spectrum.md#两个随质量单调的量)。这些结论的电荷 $e$ 在所有极限中固定。

## 两个有限的质量边界

用 $\chi_{t\pm}=c_e^2\int M^{-2}\,d\rho_{t\pm}(M)$ 及上述 $w$ 定义
$$
      t_{\rm fin}=\sup\{t:\chi_{t+}<\infty\},\qquad
      t_{\rm C}=\inf\{t:w_{t-}>0\}.
$$
左右号各自调换，两个数都不变，因为对任意 $u<t$ 有 $\chi_{u+}\le\chi_{t-}$ 和 $w_{u+}\le w_{t-}$。在[有隙校准区间](../diagonal/crossover.md#结论)中谱隙严格正，取其右端为 $t_{\rm H}^{\rm lo}=t^\diamond_e-4\kappa\lambda_K^2$，其中校准已由[跨层唯一性](../diagonal/calibration.md#单位磁通和质量坐标)确定。于是
$$
     \boxed{\qquad
       t_{\rm H}^{\rm lo}\le t_{\rm fin}\le t_{\rm C}\le t_0<\infty .
        \qquad}                                                     \tag{8}
$$
$t<t_{\rm fin}$ 时每份周期候选在 $L^{-1}J(h(\cdot/L))$ 的二维流定标下二阶矩趋零，对任意 $\operatorname{curl}h\in L^2$ 的 $L^2$ 窗成立。因有上界 $L^{-1}\chi_{t+}\|\operatorname{curl}h\|_2^2$。$t>t_{\rm C}$ 时由 (2)，该二阶矩对每枚有非零横向部分的窗至少按 $L$ 增长。因此固定质量的非零有限临界流二点只可能出现在紧区间 $[t_{\rm fin},t_{\rm C}]$。若 $t_{\rm fin}<t_{\rm C}$，开区间上 $\chi=\infty$ 且 $w=0$。这些结论容许两个边界重合，也容许跳跃。没有证明临界谱的[线性累积律 (7)](../gauge/spectrum.md#与临界流的二阶比较)。

对[精确相容的两套参数](../diagonal/calibration.md#无须隙的集合版本) $A,B'$，尺度 $\lambda$，对应 $t=a_{AB'}+\lambda^2 u$，单侧真空的 $Y$ 按三半次定标变换。可先在两侧压强都可微的稠密点用集合等式，再从给定一侧逼近。因此 $w_{B',u\pm}=w_{A,t\pm}$、$\chi_{B',u\pm}=\lambda\chi_{A,t\pm}$。事实上 $f_{B',u\pm}(s)=f_{A,t\pm}(\lambda^2s)$ 且 $e_{B'}^2=e_A^2/\lambda$。两个边界各满足
$$
        t_{*,A}=a_{AB'}+\lambda^2 t_{*,B'},\qquad
             *\in\{\mathrm{fin},\mathrm C\}.
$$
故同一相容轨道上，$(t_*-t^\diamond_e)/e^4$ 是两个确定的有限常数，使用同一参考终点。尚未比较不同轨道。该区间的存在也没有识别自旋侧的临界流，更没有给出单极算符的连续等式。
