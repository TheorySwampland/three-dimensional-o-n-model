# 用中垂面附近的单轴磁报告取得逐点严格亏损

**研究推导，待复核。** 三维最近邻零场单位球面，固定整数 $3\le N<\infty$。在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先取该温度的周期热力学极限。设 W，即磁场按自身方差归一的所有标度子列极限满足四点 Wick 式。沿 $3/2<\rho<2$ 的宽二荷纪录取[混色磁链](../duplicate/mixed.md#混色的分离极限)共同子列。使用
$$
        G(e_1)=K(e_1)=1,\qquad
        k=K-2\alpha^2G^2,\qquad \Delta=4\alpha^2G^2-K .
$$
$G,K$ 径向，由[二荷纪录的旋转估计 (2)](../../../../phase-diagram/work/neutrality/record.md#结论)可知。没有收窄到二荷局部可积的尺度。

## 结论

定义 $d>0$、$x=(d,0,0)$、$y=(-d,0,0)$、$\Sigma=\{w_1=0\}$，取面元 $dw$。置
$$
       a=G(2d),\qquad
       \ell_d=\sup_{f\in C_c^\infty(\Sigma;\mathbb R)}
           \left\{2\int_\Sigma G(x-w)f(w)\,dw
                  -\int_{\Sigma^2} f(w)G(w-w')f(w')\,dw\,dw'\right\}.
$$
这是用中垂面上全部切向光滑磁窗作线性预测所得到的方差，满足 $0<\ell_d\le a$。对任何非零位移 $v$，取 $d=|v|/2$，有
$$
 \boxed{\qquad
      2\alpha^2 G(v)^2\le K(v)
         \le 4\alpha^2 G(v)^2-\frac{\alpha^2}2\,\ell_d^2 .
        \qquad}                                                     \tag{1}
$$
左边沿用[磁链二点界 (3)](../tensor/apply.md#结论)。特别在任意 $0<c<C<\infty$，$c\le|v|\le C$ 上有
$$
               \Delta(v)\ge c_*\,\alpha^2G(v)^2,\qquad c_*>0 .
$$
$c_*$ 可对固定 $N,\rho$、纪录常数和紧区一致选取。令 $|v|=1$ 可见一访系数 $\alpha$ 比 $1/2$ 大一个固定正常数。若磁谱只有一种质量（含零质量），则 $\ell_d=a$，(1) 给全距离 $K\le(7/2)\alpha^2G^2$。本页仍允许 $k>0$。

## 一个带颜色的条件判别式

记 $X=\sqrt{2/g_R}\,s$，取纵轴 $e$，在 $e^\perp$ 内取两个实单位向量 $u_x,u_y$。各处置
$$
  P_i=(X^e_i+\mathrm i X^{u_i}_i)/\sqrt2,\qquad
  B_i=(s^e_i+\mathrm i s^{u_i}_i)^2/b_R,\qquad
        \lambda=\frac{1-u_x\cdot u_y}2,\qquad i=x,y .
$$
允许 $x,y$ 是任意互异点，此节写 $a=G(x-y)$。在一座与两点有正间隙的有界坐标盒 $A$ 给出逐点独立高斯噪声的报告，
$$
              Y_i=V(i/R)^{1/2} X_i/\sqrt{R^3}+\xi_i .
$$
$V$ 是有界、实对称、半正定的分片常值矩阵，$V e=0$，盒外取零。要求几何符合[分离词的报告 (1)](projector.md#结论)，盒可位于两点之间。

用 $\mathcal G$ 表 $A$ 上的磁协方差算子，核为 $G(z-z')I$。令
$$
 \begin{aligned}
       g_i(z)&=G(i-z)u_i,\qquad i=x,y,\\
       \delta_{ij}
         &=\big\langle V^{1/2}g_i,
                  (I+V^{1/2}\mathcal G V^{1/2})^{-1}
                                      V^{1/2}g_j\big\rangle_{L^2(A)} ,\\
       c&=\lambda a+\delta_{xy}/2,\qquad
       b_i=\delta_{ii}/2 .
 \end{aligned}
$$
$\delta$ 是高斯回归中两处横向分量的预测协方差。则
$$
 \boxed{\qquad
       c\ge0,\qquad
       \lambda^2 k(x-y)
               \le\alpha^2\left[2c^2+4c\sqrt{b_x b_y}\right].
       \qquad}                                                     \tag{2}
$$

给定报告后，作用只多出横向实场和横向负平方，故[实锥稳定性 (1)](../../continuity/cone-source.md#实铁磁图)逐份保留。对两个零方向分别作两次固定偏导，在 $x,y$ 附近各取 $m$ 枚互异、距本组中心恰为 $\epsilon$ 的卫星，各卫星方向为本组方向的共轭。写 $\nu$ 为报告后的条件期望。由[固定偏导和一次截取](../nullcone/diagram.md#复颜色与两个可选次数)，
$$
     \nu\left[B_xB_y
         \prod_{i=x,y}\prod_{l=1}^m
         \left(1+\frac{\mathrm i z_i\bar P_{i,l}}{mG(\epsilon)}\right)
          \right]
$$
是二变量实稳定式或恒零。实性用纵轴整体反号，开半平面的选择也可由实系数作共轭互换。可先在有限偶周期图上给报告，固定格距后各个有限位置读数在每份报告下以正的条件配分传到全格。取 $\epsilon$ 足够小使同组仍在原来的开侧。

先取格距极限。由[分离张量回归 (1)](projector.md#结论)，逐系数可在一次范数中换成高斯回归和形式独立余项。对有限个端点，预测均值是报告的线性读数，其联合极限为中心高斯，预测协方差如上。确实报告两律总变差趋零，且协方差算子按格胞等距嵌入后在算子范数收敛，近对部分用 $O(\epsilon^{3-\rho})$ 的行和，见[整盒预测 (2)](../matched/channel.md#额外的磁读数)。每个端点和盒留正距，因此这些预测在固定紧区具有二阶连续的高斯极限。

现在令 $\epsilon\downarrow0$ 再送 $m\to\infty$。在条件高斯计算中，所有来自预测的均值和协方差修正都在中心附近有界。同组卫星之间原来就无磁收缩。故每个 $G(\epsilon)^{-1}$ 只能由卫星去本组中心的边消掉。至多留下两枚，每一组等同于在其中心的磁二次型内把 $P_i$ 平移 $\mathrm i z_i$。形式余项不变。这也可逐项由[卫星平移](last.md#正侧的条件四次式)计算，两枚卫星的系数在送 $m\to\infty$ 以前多乘 $1-1/m$。全程是固定有限阶的分布极限，实稳定性由闭性保留。

报告只读横向颜色，所以各 $P_i$ 的条件磁均值是纯虚数。分别用实常数平移 $z_i$ 使其消去。此后两个磁槽的条件自配为 $b_x,b_y$，互配为 $c$。自配处原无条件的同点项因零方向消失，减掉预测协方差给正号的 $\delta_{ii}/2$。形式余项的二点为 $\lambda^2 k(x-y)$，由迹内积或两零方向的双线性内积平方可得。于是除以 $\alpha^2$ 后的实稳定式为
$$
   (z_x^2-b_x)(z_y^2-b_y)-4c z_x z_y
                 +2c^2+\lambda^2 k(x-y)/\alpha^2 .                  \tag{3}
$$
首项非零。只用两个一次腿同理得 $z_x z_y-c$ 实稳定，故 $c\ge0$。也可先对两个普通磁插入作一次截取，在其一次多项式中去掉纯虚条件均值。

令 $z_x=\tau z,\ z_y=z/\tau$，$\tau>0$。实根偶四次式用 $z^2$ 的判别式，得
$$
    4\left(b_x b_y+2c^2+\lambda^2 k(x-y)/\alpha^2\right)
            \le (4c+\tau^2 b_y+\tau^{-2}b_x)^2 .
$$
取 $\tau$ 的下确界给 (2)，零对角元亦可。

## 把报告压到中垂面

取 $u_x=-u_y=j$，于是 $\lambda=1$。取有界切向长方形 $D$，取 $0<\epsilon<d/2$，在 $(-\epsilon,\epsilon)\times D$ 上用
$$
                         V=\frac t{2\epsilon}jj^\top
                                     \qquad(0<t<\infty).
$$
每次先固定 $\epsilon,t,D$ 送格距极限，故精度有界。令 $G_D$ 为 $D$ 上的面核算子，$g(w)=G(x-w)=G(y-w)$ 于 $\Sigma$。则
$$
            \delta_{xx},\ \delta_{yy},\ -\delta_{xy}
                 \ \longrightarrow\
            l=t\langle g,(I+tG_D)^{-1}g\rangle_{L^2(D)} .
$$
确实用法向概率测度 $ds/(2\epsilon)$ 再拉回固定区间，核在切向离对角区域一致收敛，小于 $\eta$ 的切向行和至多 $C\eta^{2-\rho}$，因为 $G$ 径向递减。故预解式在算子范数收敛，端点行一致收敛。极限只余法向常数子空间。

这里 $0<l\le\ell_d\le a$。后二式可由面预测的变分式和镜像内积的 Cauchy 得出。具体地，$G(x,f)$ 是给定真面后点磁预测与面窗的内积，两个平方范数分别为 $a$ 和 $G(f,f)$，取限可用[整层线性预测 (4)](../onset/gap.md#硬命中至少收回线性预测)的面行和论证。等价地用[单轴预测的横向谱式](obscure.md#只恢复二荷的谱代价)，有
$$
          \ell_d=\int \frac{B_d(p)^2}{B_0(p)}\,\frac{d^2 p}{(2\pi)^2}
                 \le\int B_{2d}(p)\,\frac{d^2 p}{(2\pi)^2}=a .
$$
单一质量时逐频取等。

代入 (2)，$c=a-l/2,\ b_x=b_y=l/2$，得到
$$
           k(2d)\le\alpha^2\left[2(a-l/2)^2+2(a-l/2)l\right]
                         =\alpha^2(2a^2-l^2/2).
$$
最后 $l$ 是 $2G(x,f)-G(f,f)-\|f\|_2^2/t$ 在 $L^2(D)$ 上的上确界。任一预定的光滑紧支面窗都能用充分大的 $D$ 覆盖，再送 $t\to\infty$。故可以 $l\uparrow\ell_d$，即得 (1)。

在紧比区间取同一非负非零光滑面窗。$G(f,f)$ 由 $\rho<2$ 一致上控，$G(x,f)$ 一致有正下界，因正 Yukawa 混合与 $G(1)=1,\ G(1/2)\le C_0'$ 的对数凸性给每个固定正距离的一致正底。优化这张窗的倍数即得 $\ell_d$ 一致有正下界。$a$ 也一致有上界，得所述紧比结论。

此法使用的每一份报告都在三维盒内先取格距极限。没有假设在原格点单层精度按面元放大以后，报告仍满足三维的总变差定理。
