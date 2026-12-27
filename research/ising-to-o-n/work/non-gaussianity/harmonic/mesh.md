# 格点上带幂误差的四阶紧性

**研究推导，待复核。** 将[极限四阶紧性](../forecast/compact.md)的一部分在格点直接量化。关键是先控制两位置靠近或触及盒边界的质量，再对其余位置用[空带的固定阶插值](../forecast/spaced.md#固定阶的插值)。这里不需先取四阶张量的弱极限。

## 设定和结论

沿用[分离磁腿](../forecast/spaced.md#结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点先取该温度周期热力学极限、W 和 $3/2<\rho<2$ 的宽二荷纪录。取固定闭立方盒的格点 $D$，$n=R^3$。主窗单位的实磁列 $Y$ 有单色协方差 $K$，$K v=v$，$\|v\|_2=1$，$v_i\asymp n^{-1/2}$。记 $\eta^4=1-\mathbb E(v^\top Y^1)^4/3$，$\eta\to0$。

窗 $f$ 是 $D$ 上的实函数，读数用权 $F(f)=f/\sqrt n$。写
$$
   E(h)=n^{-1}h^\top K h,\qquad
   S(f,g;u,w)=\eta^{-4} S_R(F(f),F(g);F(u),F(w)),
   \qquad d(f)=S(f,f;f,f),
$$
其中 $S_R$ 是[两对变量的四阶型](../summable/average.md#两对变量的正性)，在 $Y$ 的单位下计算。$d(\mathbf1)\asymp1$ 由主窗比较得到。

存在固定 $\gamma_0>0$，对每个 $0<\gamma\le\gamma_0$ 和所有格距相关窗，
$$
 \boxed{\begin{gathered}
       |h|,|f|,|g|,|k|\le1,\qquad E(h)^{1/2}\le\eta^\gamma\\
       \Longrightarrow\qquad
            |S(h,f;g,k)|\lesssim_\gamma\eta^{\gamma/16}.
 \end{gathered}}                                                     \tag{1}
$$
同样适用于 $\eta^{-4}$ 倍的四阶联合累积量，允许全部颜色，$h$ 各色分量分别满足条件即可。也可把 $E(h)^{1/2}$ 换成下述任一量。

* [格点一阶范数](symbol.md#有限盒上的负阶范数)的对偶范数，对全格测试 $\psi$ 以 $n^{-1}\sum_i h_i\psi_i$ 配对。
* 对边长至多 $R\eta^\gamma$ 的矩形格胞分割，要求 $h$ 在每胞的平均模至多 $\eta^\gamma$。这里的条件是平均值取模，胞内仍允许逐格任意变号。

## 横向真报告给出的局部质量

记
$$
      \mu(i,j)=S(\mathbf1_{\{i\}},\mathbf1_{\{j\}};\mathbf1,\mathbf1),
       \qquad m(B)=\mu(B,D).
$$
$\mu$ 是非负测度，也是半正定矩阵。存在固定 $\epsilon>0$，令
$$
       L_B=\max\left(\eta^\epsilon,
                         \frac{\|K\mathbf1_B\|_\infty}{\inf_D K\mathbf1}\right).
$$
则对任意格点子集 $B$，
$$
 \boxed{\qquad
         \mu(B,B)\lesssim L_B\,m(B)+\eta^{4\epsilon},
             \qquad m(B)\lesssim L_B .
       \qquad}                                                      \tag{2}
$$
这里 $K\mathbf1\asymp1$ 由 $Kv=v$ 得到。下面将[两次横向报告 (1)](../forecast/four.md#结论)的误差保留到格点。

取 $a=\mathbf1$，$b=\mathbf1_B/L_B$，$s\in(0,1/8]$ 固定，只在一根横色上用真实高斯报告，其对角精度与逆式为
$$
        Q=\operatorname{diag}\frac{s b}{Ka-sKb},\qquad
        T=(I+QK)^{-1}.
$$
有 $\|Q\|\lesssim\eta^{-\epsilon}$，$Ta=a-s b$，$h_0=(I-T)b$ 满足 $|h_0|\le2s b$，末式用 $QK b\le s b/(1-s)$ 求几何级数。

在 $U=(-\mathrm iY^0,Y^\perp)$ 的时间色和报告色上，写两列为时间加减报告色。取闭未来方向 $((j+2)a,j a)$ 和 $(2b,0)$，其中 $j=0,1$。由[实铁磁图锥管](../../continuity/cone-source.md#实铁磁图)，逐记录的真实后验仍有实稳定逼近，因为新增的只有实横场和非正横色平方。由[一次对数导数的交错](../forecast/factor.md#一张有限表)，第一方向三次、第二方向一次的后验四阶累积量非正。对这两个方向，逆式在时间色不变，在横色乘 $T$，故新两列分别为
$$
      x=(j+2)a-s b,\qquad y=j a+s b,
             \qquad dx=2b-h_0,\qquad dy=h_0 .
$$
取[真报告的幂次精度 (2)–(3)](power.md#结论)和[混合标记](adaptive.md#实验及结论)。先将两份逆向标记乘 $\eta^\epsilon$，逐点权就至多 $C v_i$。取 $\epsilon$ 小于该定理的容许精度指数，且 $8\epsilon$ 小于四阶误差的额外指数。恢复四根标记及 $\eta^{-4}$ 单位后，取真实报告的期望，误差为 $O(\eta^{4\epsilon})$。因此由[两列的四阶恒等式](../forecast/four.md#四阶型)，
$$
           S(x,2b-h_0;y,y)+S(x,x;y,h_0)\ge-C\eta^{4\epsilon}.       \tag{3}
$$
所有窗都在观测前固定。这里对每个 $B$ 直接取期望，常数一致，无需对集合数付费。

写 $M=S(a,a;b,b)$，$D_1=S(a,a;a,b)$，$D_3=S(a,b;b,b)$，$e=\eta^{4\epsilon}$。按[同一精度的两种起点](../forecast/four.md#同一精度的两种起点)，由 (3) 对非负 $y$ 用逐对符号及 Cauchy 得
$$
 S(b,b;y,y)\le C\left(s^{-1} S(a,b;y,y)+S(a,a;y,b)+s^2 S(b,b;y,b)\right)+C_s e .
$$
$j=0$ 给 $s^2d(b)\le C(sD_3+sM+s^3d(b))+C_s e$。固定小 $s$，用 $D_3^2\le M d(b)$ 消去，得到 $d(b)+D_3\lesssim M+e$。$j=1$ 时重选更小的 $s$，由 $|S(a,b;a,b)|\le\sqrt{D_1D_3}$ 得
$$
           M\le C'(s^{-1}D_1+\sqrt{D_1 M}+s M)+C'_s e.
$$
吸收后乘 $L_B^2\lesssim1$ 得 (2) 首式，第二式用 $m(B)^2\le d(a)\mu(B,B)$。

## 去掉薄带

设 $0<\delta\le\epsilon/4$ 且 $\delta<1/8$，$r=\eta^\delta$。以下距离以 $R$ 为单位。由 $K_{ij}\lesssim n^{-1}((1+|i-j|_\infty)/R)^{-\rho}$，宽 $Cr$ 的盒边界带 $B$ 满足 $\|K\mathbf1_B\|_\infty\lesssim r$，因为沿二维平面求和时 $\rho<2$。直径 $Cr$ 的格胞则有 $\|K\mathbf1_B\|_\infty\lesssim r^{3-\rho}$。舍入误差用[磁亏损下界 (2)](../forecast/spaced.md#体窗尺度)，$R\eta^\delta\to\infty$。

用边长 $r$ 的胞及其固定倍放大覆盖对角带，放大胞仍有界重叠。对各胞的 (2) 首式求和、对边界带用第二式，得到
$$
 \begin{aligned}
    &\mu\{(i,j):\min(|i-j|_\infty/R,
                    \operatorname{dist}(i,\partial D)/R,
                    \operatorname{dist}(j,\partial D)/R)\le C r\}\\
    &\hspace{30mm}\lesssim r+r^{3-\rho}+r^{-3}\eta^{4\epsilon}\lesssim r .
 \end{aligned}                                                       \tag{4}
$$
其中 $\operatorname{dist}$ 按原格点计步。以下称这一集合为薄带。

## 只在第一位置作卷积

取 $0<\delta<\beta<1/4$，沿用 (4) 的 $\delta$。令 $H=\lfloor R\eta^\beta\rfloor$，把 $\mu$ 在盒外补零。存在支在 $[-H,H]^3$ 的卷积权 $w$，满足
$$
   \|w\|_\infty\lesssim H^{-3},\qquad
   \|\nabla w\|_\infty\lesssim H^{-4},\qquad
   \sum_{i,j}|\mu(i,j)-(w*_1\mu)(i,j)|\lesssim_{\delta,\beta} r .
                                                                    \tag{5}
$$
这里 $\nabla$ 是单位格差分，$*_1$ 只动首位置。

事实上，
$$
         n^2\mu(i,j)=n\eta^{-4}S_R(e_i,e_j;F(a),F(a)).
$$
两枚体窗都在盒内为常数。在薄带之外，把 $i$ 移动 $H$ 格，两个自由点间隔及各自光滑邻域都保留 $r$ 级宽度。由[分离磁腿的固定阶插值](../forecast/spaced.md#固定阶的插值)，每次只动一个坐标时，右侧都有固定次数 $P$ 的多项式逼近，误差 $O(\eta)$，只须在乘 $\eta^{-4}$ 前选精度 $O(\eta^5)$。其余坐标可在所取区间任意变动。

在 $[-H,H]$ 用固定非负光滑内支权 $\chi(l/H)$ 乘 $H^{-1}$ 和 $l/H$ 的次数至多 $P$ 的多项式，使所得权求和再生所有该次数以内多项式的零点值。取 $\chi$ 在原点附近为正，缩放后的 Gram 阵趋于正定阵，故多项式系数一致有界。三份积给 $w$ 及所列差分界。逐坐标再生，薄带外的误差至多 $C n^{-2}\eta$。薄带内两项的绝对和由 $\|w\|_1\lesssim1$ 及稍放宽的 (4) 控制，卷积伸出盒外的一层同理。这证明 (5)，没有将插值余项乘可能任意大的 $R$。

## 高频窗

由 (5)，$|h|\le1$ 时有
$$
      0\le S(h,h;a,a)
         \lesssim r+\sup_i\left|\sum_l w(l-i) h_l\right|.
$$
在[磁谱比较 (5)](symbol.md#有限盒上的负阶范数)中取 $\psi_l=n w(l-i)$，其一阶范数至多 $C(R/H)^{5/2}$，故右边至多
$$
                      C_{\delta,\beta}
                         (\eta^\delta+\eta^{-5\beta/2} E(h)^{1/2}).  \tag{6}
$$
若用胞平均条件，胞内扣去一份权值，用 $\|\nabla w\|_\infty$ 及相交胞总体积 $O(H^3)$，卷积模至多 $C(\eta^\gamma+R\eta^\gamma/H)$，这里 $\gamma>\beta$。

固定 $\beta=\gamma/4$，$\delta=\gamma/8$，取 $\gamma_0$ 小到满足以上限制。最后由[两对变量的正性](../summable/average.md#两对变量的正性)，
$$
           |S(h,f;g,k)|^2\le S(h,h;a,a)d(a).
$$
确实固定第二对的两个点作 Cauchy，再对非负权求和。由 (6) 得 (1)，用三个配对的代数关系即得全色结论。
