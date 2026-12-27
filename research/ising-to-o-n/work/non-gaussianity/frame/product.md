# 两个不同磁窗的亏损相乘

**研究推导，待复核。** 在三、四分量，正交轴的负关联给[实场定向](orient.md)另一种加强。这里把两处各自的磁亏损都保留。拼到宽纪录时，即使大窗的亏损与两端普通磁核的比值相乘有界而不消失，二荷与普通磁核的比值仍须渐近相同。

## 有限图不等式

有限零场铁磁球面图，$N=2,3,4$，$z=X+\mathrm iY$ 为两个实轴之和的复记号。对任意非负窗 $f,w$，令
$$
 \begin{gathered}
     G(f,w)=\langle z_f\bar z_w\rangle=L>0,\qquad V_f=G(f,f),\\
     B(f,g;h,k)=\tfrac12\{G(f,h)G(g,k)+G(f,k)G(g,h)
                         -\langle z_f z_g\bar z_h\bar z_k\rangle\},\\
     D_f=B(f,f;f,f),\qquad
     \Delta_f=D_f/V_f^2,\qquad d_{f|w}= B(f,w;w,w)/L .
 \end{gathered}
$$
如此 $d_{f|w}$ 与[局部亏损](orient.md#结论)一致。对所有整数 $j\ge2$，
$$
 \boxed{\begin{aligned}
   B(f,f;w,w)&\le 4\sqrt{D_f D_w},\\
   0\le 1-\frac{\langle z_f^j\bar z_w^j\rangle}{j!\, L^j}
     &\le \binom j2\,16^{1/3}
          \left(\frac{V_f d_{f|w}}{L^2}\right)^{2/3}\Delta_f^{1/3}.
 \end{aligned}}                                                    \tag{1}
$$
右端也可交换 $f,w$。第一式给任意四根有号腿的界
$$
       |B(f,g;h,k)|\le 4(D_{|f|}D_{|g|}D_{|h|}D_{|k|})^{1/4}.       \tag{2}
$$
有号腿按实多线性延拓。

## 先换配对方向再作两次 Cauchy

按[两对变量的分解](../summable/average.md#两对变量的正性)，用实轴定义
$$
       a(fg;hk)=\langle X_f X_g\rangle\langle Y_h Y_k\rangle
                       -\langle X_f X_g Y_h Y_k\rangle .
$$
本页的 $B$ 是该文 $S$ 的四倍，于是
$$
                  2B(f,w;f,w)-B(f,f;w,w)=4a(ff;ww).
$$
右侧非负。这也是[两块振幅负关联](../../os/vector/cluster.md#振幅单调差与正链权)的直接应用，把 $X,Y$ 放在互异块，每块至多两轴。给定振幅后两块独立，两个条件平方均值分别随第一块振幅递增、递减。相同论证对任意四枚非负窗给 $a(fg;hk)\ge0$，故 $B$ 的各项非负。

令 $M=B(f,f;w,w)$，$R_f=B(f,f;f,w)$，$R_w=B(f,w;w,w)$。固定一对非负窗，$B$ 在另一对上[半正定](../traceaxis/exchange.md#正交亏损的符号)。因此
$$
      M\le 2B(f,w;f,w)\le2\sqrt{R_f R_w},\qquad
                   R_f^2\le D_f M,\qquad R_w^2\le D_w M .
$$
首式右边同时替换两项给 $M\le 4\sqrt{D_fD_w}$，只替换一项给 $M^3\le16 D_f R_w^2$。除以 $L^6$ 后用[同一对窗的不重复概率](../duplicate/interpolate.md#同一对窗的无碰撞概率)，任意 $j$ 只需支付 $\binom j2$ 乘二荷的相对亏损，故得 (1)。对不同的非负腿，
$$
    B(f,g;h,k)^4\le B(f,f;h,h)B(f,f;k,k)
                           B(g,g;h,h)B(g,g;k,k).
$$
再用第一式和逐项非负即得 (2)。有限支撑在局部极限仍成立。

## 内外两尺度

现在取三维最近邻单位球面，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取同温零场周期热力学极限。取二进的宽二荷纪录 $r\le s$，$3/2<\rho<2$，沿用[大窗单位](span.md#结论)的 $g_s,b_s,d_s=b_s/g_s$ 与高低有界的大窗 $U=U_s$，$\Delta_s=\Delta_U$。取 $\Delta_r$ 为 $Q_r$ 均匀磁窗自身方差归一的亏损。去掉正标量归一时该值不变。对 $x\in Q_{s/4}$，$f_x$ 取支在 $x+Q_{r/8}$、逐点高度至多 $C/r^3$ 的非负概率窗，$w$ 仍为该文侧盒中的非负窗。无需 W 就有
$$
 \boxed{\qquad
    0\le \operatorname{av}_x
       \left(1-\frac{\pi[z_{f_x}^j\bar z_w^j]}
                         {j!\,G(f_x,w)^j}\right)
         \ \lesssim\ j^2
            \left(\Delta_s\sqrt{\Delta_r}\,\frac{g_r}{g_s}\right)^{2/3}.
       \qquad}                                                      \tag{3}
$$
确实，按[平移平均 (3)](span.md#空间平均只损失一次大窗亏损)，$G(f_x,w)^2\asymp g_s$，$\operatorname{av}_x d_{f_x|w}\lesssim\Delta_s$。该处只用 $\operatorname{av}_x f_x\lesssim s^{-3}$，故窗形可以变化。$D_{f_x}\lesssim g_r^2\Delta_r$ 由平移、各槽非负和[普通磁盒比较](../twoplane/regular.md#结论)给出。用 $M^3\le16D_{f_x}R_w^2$ 及 Jensen 即证。

设 W 并令 $r,s\to\infty$。则
$$
  \boxed{\quad
        \Delta_s\sqrt{\Delta_r}\,g_r/g_s\longrightarrow0
          \qquad\Longrightarrow\qquad d_s/d_r\longrightarrow1 .
       \quad}                                                       \tag{4}
$$
当尺度比有正底，用[紧倍率](rigid.md#分离词)。在 $r/s\to0$ 时，若内核有向外正则半径，取固定窗形，用[两根分离外腿 (5)](span.md#与双弱腿的相对系数相接)接 (3)，还有
$$
           (1-d_s/d_r)_+^3
               \lesssim \Delta_s^2 \Delta_r(g_r/g_s)^2+o(1).
$$
若缺少该正则性，按[内缩](../blocktilt/inside.md#内侧再取一份纪录)取 $l\ll r$，$d_l/d_r\to1$，内核有向外正则半径。内缩的最大档数可任意慢地发散。对每个固定 $k$ 和 $l=2^{-k}r$，$g_l\sqrt{\Delta_l}\lesssim 2^{6k} g_r\sqrt{\Delta_r}$，因为去掉质量归一后小窗四点差不超过大窗，且上述内缩过程只用宽纪录候选。于是可使 $\Delta_s\sqrt{\Delta_l}\,g_l/g_s\to0$。用 $l,s$ 已证的结论即可。

在 W 下 $\Delta_r\to0$，这可用[大窗](span.md)中的非负光滑窗包住指示窗，配合普通磁盒比较。因此 (4) 也适用于 $\Delta_s g_r/g_s$ 有界的整段。它没有控制 $\Delta_s\sqrt{\Delta_r}\,g_r/g_s$ 无界的两尺度。
