# 同心环互信息的一阶模边值条件

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 的任一伸缩不动磁聚点。使用[完整物理共形群](../fixed/group.md)、[分区梯度的模公式 (3)](../selection/score.md#两片正离时的三个完整模读数)及[整外部的实闭空间 (1)](../cofinal/band.md#一侧无界的普通互信息)。在同心环变薄时，梯度范数只用一份多项式上界。本页把内外两槽的关系移到同一外部代数上，在固定解析平均后，得到任意幂精度的 KMS 边值条件。除一份明确的 $\cosh$ 因子外，非齐次项完全不含环宽。

## 两半径的精确交叉式

写 $M_R$ 为时间零半径 $R$ 的盘代数，
$$
  K_R=-\log\Delta_{M_R,\Omega}=\pi(RH-C/R),\quad
   M=M_1,\quad K=K_1,\quad
   J=J_M,\quad \Delta=\Delta_M,\quad \sigma_s=\operatorname{Ad}\Delta^{is}.
$$
群生成元按[完整盘模对数 (1)](../fixed/group.md#结论)。令
$$
   A_h=M_{e^{-h}},\quad B_h=M_{e^h}',\qquad
   G_h=G(A_h:B_h),\quad F_h=G_h/\cosh h
                       \qquad(0<h<1).
$$
$G$ 是[正规互信息梯度](../cofinal/score.md)。由[互离片的产品上盖 (5)](../cofinal/first.md#正离物理片给出统一产品上盖)，$\|F_h\|\le C h^{-3}$。由[平面反演](../fixed/inversion.md#磁层与完整模共轭) $J A_h J=B_h$。并且
$$
        F_h\in\overline{(B_h')_{\rm sa}\Omega}
                         \cap\overline{(A_h')_{\rm sa}\Omega},
                    \qquad F_h\perp\Omega .
$$
第一份闭包由[无界互信息](../cofinal/band.md#一侧无界的普通互信息)，另一份同样只用单端酉扰动下互信息不变。

对任意有界自伴 $X\in A_h,\ Y\in B_h$，有
$$
 \boxed{\qquad
      \langle F_h,YX\Omega\rangle-\langle YX\Omega,F_h\rangle
                           =2\langle Y\Omega,K X\Omega\rangle .
         \qquad}                                                    \tag{1}
$$
内积第二槽线性。事实上[三项公式 (3)](../selection/score.md#两片正离时的三个完整模读数)中并片项为零。内侧项是 $i\langle Y\Omega,K_{e^{-h}} X\Omega\rangle$，外部项因对偶且这类模交叉元为纯虚数，等于 $i\langle Y\Omega,K_{e^h} X\Omega\rangle$。两片之和给 $2i\cosh h\langle Y\Omega,K X\Omega\rangle$，由上式中的盘式即可。

说明最后一句的域。先取两槽都为紧内支撑并对共形群作足够小的光滑平均，使真空像在群光滑域上。对任一有界自伴测试，由开区穷竭及有界强星逼近，再把平均核缩小，得到这类测试的有界逼近。由[交叉模谱 (2)](../selection/score.md#一份交叉读数)，每一只盘的交叉型都在该逼近下连续。因此 (1) 不要求 $X\Omega$ 在 $K$ 的算子域，特别适用于下面逐项的模平移。

## 两份真实边界

固定 $h_0>0$、有界 $Z\in B_{h_0}$。令 $f$ 是闭带 $|\Im z|\le1/2$ 的邻域上的全纯函数，满足带内
$$
       \sup_{|\tau|\le1/2}|f(s+i\tau)|\le C_f e^{-\alpha_f s^2},
                    \qquad\alpha_f>0 .
$$
取弱积分
$$
         Z_\pm=\int_{\mathbb R} f(s\mp i/2)\sigma_s(Z)\,ds,
                    \qquad g_h(W)=\langle F_h,W\Omega\rangle .
$$
则对任何 $Y\in B_h$，允许 $Y$ 随 $h$ 改变，对每个 $N>0$ 有
$$
   \boxed{\quad
      \left|g_h(YZ_+-Z_-Y)
                     -2\langle Y^*\Omega,K Z_+\Omega\rangle\right|
                 \le C_{N,f,h_0}\|Y\|\|Z\|h^N .
       \quad}                                                       \tag{2}
$$
这里 $Z_\pm$ 在 $M'$ 内，不要求完整积分在 $B_h$ 内。按模参数取 $Z_+$ 的虚时移 $-i$ 得 $Z_-$，可对加热核在相应带内平移读出。若 $f$ 只在所给有限带上定义，这一句只取两个边值。

先设 $Y,Z$ 自伴，$f$ 在实轴为实，令 $X=J Z J\in A_{h_0}$，$X_s=\sigma_s(X)$。因 $\Delta^{is}$ 与 $J$ 对易，
$$
        \sigma_s(Z)\Omega=\Delta^{1/2}X_s\Omega,\qquad
        Z_+\Omega=\int f(s) X_s\Omega\,ds .                        \tag{3}
$$
第二式在 $\log\Delta$ 的每个有限谱带上把积分线从 $s-i/2$ 移到实轴即可，因
$e^{is\lambda} e^{\lambda/2}=e^{i(s-i/2)\lambda}$。再放开谱带。右端也在 $K$ 的定义域中，因 $f$ 及其实导数可积。且 $Z_+^*=Z_-$。

固定 $0<\gamma<1/(2\pi)$，$L_h=\gamma\log(1/h)$。当 $|s|\le L_h$、$h$ 足够小时，有
$$
                 X_s\in A_h,\qquad \sigma_s(Z)\in B_h .             \tag{4}
$$
对第一式用盘模群的几何作用。单位双锥的两条有号径向光坐标在 $(-1,1)$，模群使各坐标的 $\operatorname{artanh}$ 平移 $\pm\pi s$，由单位盘的[模速度](../fixed/group.md#结论)或轴上分式公式即可。因此原半径 $e^{-h_0}$ 的双锥在模平移后离两端仍有 $c_{h_0}e^{-2\pi|s|}$ 的余量。该量超过 $1-e^{-h}$。第二式用 $J$ 得到，不必跟踪外部穿过无穷远的坐标。

在 $|s|\le L_h$ 用 (1) 对 $X_s$ 积分。把积分放到整个实轴，左侧费用由 $\|F_h\|\le Ch^{-3}$ 与 Gaussian 尾控制，右侧用 $X_s\in M,\ Y\in M'$ 的交叉模谱上盖 $C\|Y\|\|Z\|$。可把右侧积分写成 $K Z_+\Omega$ 的矩阵元，先对 $K$ 截谱，再用同一谱尾和 (3)。于是
$$
         \langle F_h,YZ_+\Omega\rangle-
                  \langle YZ_+\Omega,F_h\rangle
             =2\langle Y\Omega,K Z_+\Omega\rangle
                       +O_{N,f,h_0}(h^N\|Y\|\|Z\|).
$$
将 $Z_+$ 暂时截在 $|s|\le L_h$，则 $Y Z_+^{\rm cut}$ 在 $B_h$ 内，由 $F_h$ 的实闭包性质，
$$
      \langle Y Z_+^{\rm cut}\Omega,F_h\rangle
             =\langle F_h,(Z_+^{\rm cut})^* Y\Omega\rangle .
$$
撤去截断再付同阶的尾，给出 (2)。一般 $Y,Z$ 取自伴实虚两部，$f$ 用 $f(z)$ 与 $\overline{f(\bar z)}$ 的半和及差除以 $2i$，按复线性相加即可。

若 $Y^*\Omega$ 与 $Z\Omega$ 在相互正交的共形子表示中，非齐次项为零，因为这些子空间约化 $K$ 的谱。例如真应力与标量初级的不同子表示即有这种正交性。此处的直接量词为有界算子，不能先把未受控的点场代入误差项。

## 两个不同厚度

若 $0<h'\le h$，对同一 $f,Z$ 及任意 $Y\in B_h\subset B_{h'}$，
$$
  \boxed{\qquad
     |(g_h-g_{h'})(YZ_+-Z_-Y)|
                    \le C_{N,f,h_0}h^N\|Y\|\|Z\| .
          \qquad}                                                   \tag{5}
$$
这是 (2) 消去同一只 $K$。以下给它在固定观测量上的一个具体推论。

## 半个模周期

事实上单份外部读数不必先在模时间作卷积。固定 $h_0>0$，$Z\in B_{h_0}$。对任意固定的模时间紧段、任意整数 $j\ge0$、$0<\epsilon<1/2$ 有
$$
 \boxed{\quad
      \left|\partial_s^j
           [g_h(\sigma_s(Z))-g_h(Z)]\right|
              \le C_{h_0,j,\epsilon}h^{1/2-\epsilon}\|Z\|.
          \quad}                                                    \tag{6}
$$
常数还可依赖紧段。相同的估计适用于 $A_{h_0}$。这里没有控制常数项 $g_h(Z)$ 随 $h$ 的变化。

### 互信息梯度的上界

先改进所用的多项式。设 $\mathcal I_h=I(A_h:B_h)$。有
$$
                   \|F_h\|\le C_\epsilon h^{-3/2-\epsilon}.         \tag{7}
$$
确实由[原格圆盘分离 (1)](../guard/square.md#任意预读真角后的矩形与圆盘分离)和[整外部的传递](../cofinal/arc.md#结论)，$\mathcal I_h\le C h^{-1}$。任一有限输出的对数似然 $L$ 按[真实边缘乘积的相对谱 (2)](../cofinal/score.md#真实边缘乘积的相对谱)取样。记产品上盖常数为 $K_*$，则
$$
   E L\le\mathcal I_h,\quad
   \Pr(L<-w)\le e^{-w},\quad
   \Pr(L>\log K_*+w)\le C e^{-w/3}.
$$
故 $E L_+\le1+\mathcal I_h$，在 $L\le2(1+\log K_*)$ 上用此一次矩乘高度控制正部的二次矩，负部及更高尾的二次矩有绝对上盖。于是
$$
               E L^2\le C(1+\mathcal I_h)(1+\log K_*).
$$
由[产品支配 (5)](../cofinal/first.md#正离物理片给出统一产品上盖)，$\log K_*\le C_\epsilon h^{-2-2\epsilon}$。令有限输出趋于最优，其纯化上的中心化对数向量范数趋于 $\|G_h\|$，见[同一线性读数 (1)](../cofinal/score.md#同一线性读数)，即得 (7)。

### 相反两侧的实闭包

反酉 $J$ 交换 $A_h,B_h$，保持真空。因此
$$
                             J F_h=F_h.                             \tag{8}
$$
可在有限输出中对调两端并取复共轭。新的联合态是旧联合态的相应复共轭，熵及近最优误差保持，中心化对数向量压回后恰为旧向量的 $J$ 像。用真实梯度的唯一性即得 (8)。

设 $Z=Z^*$，考虑
$$
             b_h(z)=\langle F_h,\Delta^{iz}Z\Omega\rangle ,
                       \qquad 0\le\Im z\le1/2 .
$$
由 $Z\in M'$ 的 Tomita 关系 $J\Delta^{-1/2}Z\Omega=Z\Omega$，该带内部全纯，到边连续，模长至多 $C_\epsilon h^{-3/2-\epsilon}\|Z\|$，由谱积分即得。对
$$
             |s|<L_h^*=(2\pi)^{-1}\log(1/h)-C_{h_0}
$$
取 $C_{h_0}$ 足够大，(4) 所用的同一几何给 $\sigma_s(Z)\in B_h$。因 $F_h$ 在 $(B_h')_{\rm sa}\Omega$ 的实闭包内，$b_h(s)$ 为实数。另一方面由 (8)，
$$
             b_h(s+i/2)
              =\langle F_h,J\sigma_s(Z)\Omega\rangle
              =\overline{b_h(s)}=b_h(s).
$$
因此在 $|\Re z|<L_h^*$ 有周期 $i/2$ 的全纯延拓，直接按边值相等拼合。以 $w=e^{4\pi z}$ 为变量，它在
$e^{-4\pi L_h^*}<|w|<e^{4\pi L_h^*}$ 上全纯，保留同一上界。第 $m\ne0$ 个 Laurent 系数的绝对值至多
$$
               C_\epsilon h^{-3/2-\epsilon}
                   \|Z\|\,\big(C_{h_0}' h^2\big)^{|m|}.
$$
在任意紧模时间段内，连同所取固定次导数一起求和得到 (6)。一般 $Z$ 用实虚分解。内部取 $J$ 共轭即可。

## 内外两槽之间的精确定位

(1) 另有一个不需先在模时间上平均的后果。令
$$
       \mathcal N_h=\mathcal R(\{e^{-h}<|x|<e^h\}),\qquad
                 0<h'\le h .
$$
则
$$
       \boxed{\qquad
        F_{h'}-F_h\in
                \overline{(\mathcal N_h)_{\rm sa}\Omega}.
              \qquad}                                               \tag{9}
$$
确实同一测试 $X\in A_h\subset A_{h'},Y\in B_h\subset B_{h'}$ 代入 (1)，右边完全相同。故差向量同全部 $Y X\Omega$ 的内积均为实数，$X,Y$ 取自伴。两端对易，所以它们的这类乘积的实线性包在 $A_h\vee B_h$ 的自伴部上强稠密，按 Kaplansky 亦可先固定范数。由[实闭包的辛正交](../cofinal/band.md#一侧无界的普通互信息)，差向量在 $(A_h\vee B_h)'$ 的自伴真空实闭包内。由[精确对偶与去弧](../cofinal/conditional.md#平面曲线的拼合)，对易子恰是 $\mathcal N_h$。这里得到的是**整只薄环的代数**，比单独对两端分别作实正交得到的两个闭空间之交给出更多限制。

特别，任一给定向量 $\eta$ 若已有
$$
        \sup_{\|X\Omega\|\le1,\ X=X^*\in\mathcal N_h}
                         |\langle X\Omega,\eta\rangle|
                                   \le C_\eta h^{3/2+\epsilon}
$$
则 $\langle F_h,\eta\rangle$ 在全部 $h\downarrow0$ 有极限。由 (7) 取其中的指数损失小于 $\epsilon$，在每个二进档内用 (9)，档间几何求和即可。这一足够条件尚未对标量初级态验证。即使给出收敛和模不动性，(6) 也只约束非常数成分，未据此宣称常数项为零。
