# 在同一份振幅上分别读取两个角二点

**研究推导，待复核。** 对[按访问间距的比较](apart.md)另有双平面形式。后者的近对角上界对全部 $\rho<3$ 都有正幂余量。代价是远对角多出两条桥分别接到两枚近窗的项。下文没有把不同上界中的近项与远项混用。

## 有限图

任意有限零场铁磁球面图，$N\ge4$。取两个正交平面 $A,B$，平面内实色分别为 $X,Y$ 和 $Z,U$，都乘 $\sqrt2$ 并含实际半径。给定各点这两个平面的半径和其余坐标，在两张条件独立角图上分别取普通二点 $G^A,G^B$，取非负窗 $F,W$，令
$$
 \begin{aligned}
   u_i&=G^A(i,F),& v_i&=G^B(i,W),\\
   L_A&=G^A(F,F),& L_B&=G^B(W,W),\\
   d^A_{ij}&=\widehat{\langle X_i X_F Y_j Y_F\rangle},&
   d^B_{ij}&=\widehat{\langle Z_i Z_W U_j U_W\rangle}.
 \end{aligned}
$$
帽子表示给定上述资料。对任意非负 $\lambda$，写
$$
     M_i=\frac{u_i v_i}{\sqrt{(1+L_A)(1+L_B)}},\qquad
                 M(\lambda)=\sum_i\lambda_i M_i.
$$
所有读数均非负，且以 $V$ 为原图普通二点，有
$$
     \left(\int T(\lambda)\,d\mu_{FW}\right)^2
        \le C(1+V(F,F))(1+V(W,W))\,\mathbb E M(\lambda)^2 .        \tag{1}
$$
事实上 $\mathbb E u_i v_i=\langle X_i X_F Z_i Z_W\rangle=\int T_i\,d\mu_{FW}$。Cauchy 及两枚磁窗的实轴四阶界给出 (1)。

置
$$
   D^F_{ij}=\tfrac12\int T_i T_j\,d\mu_{FF},\qquad
   D^W_{ij}=\tfrac12\int T_i T_j\,d\mu_{WW},\qquad
       Q_{ij}=\int T_i^1 T_j^2\,d\Pi_{(F,W),(F,W)} .
$$
采用[指定普通桥](../traceaxis/active.md#普通链的绝对时间)的单位。则
$$
 \boxed{\quad
       \mathbb E M_i M_j\lesssim
           (\sqrt{D^F_{ij}}+\sqrt{Q_{ij}})
           (\sqrt{D^W_{ij}}+\sqrt{Q_{ij}}).
          \quad}                                                    \tag{2}
$$

由[按位置使用两个角度](apart.md#有限图上保留位置对)，
$$
       \frac{u_i u_j}{1+L_A}
                  \le \sqrt{2 d^A_{ij} G^A(i,j)}+2d^A_{ij}
$$
和 $B$ 块的同一式成立。另一方面
$$
      \mathbb E d^A_{ij}G^B(i,j)=D^F_{ij},\quad
      \mathbb E d^B_{ij}G^A(i,j)=D^W_{ij},\quad
      \mathbb E d^A_{ij}d^B_{ij}=Q_{ij}.
$$
前两式用一条桥的两处切口。第三式把四根不同实色各自的两枚标签接起，在 $i$ 和 $j$ 各拼一条 $F,W$ 桥。每枚切口都保留停留的实际时间，两枚可以同点。这也是[按实色读一访](../traceaxis/color.md#一份公共的底层测度)分别给两平面的形式。
展开乘积再逐项 Cauchy 即得 (2)，其中第一项把根号内的因子交叉配对。

## 两条桥的一访上界

对任一非负窗 $h$ 写 $U_i(h)=\tfrac12\langle z_i^2\bar z_h^2\rangle$，$z=(X+\mathrm i Y)/\sqrt2$。对任意 $t>0$，
$$
                Q_{ij}\lesssim t^{-2}U_i(F+tW)U_j(F+tW).             \tag{3}
$$
确实，用固定反号源 $\bar z_h$ 的生成式 $\langle\exp(a z_i+b z_j+\bar z_h)\rangle$。由[同号源的稳定性](../reconnect/pin.md#钉点后的同号源)，对 $a,b$ 在零点各求两次导数，混合导数不超过两份单独二阶导数的乘积。这里可以对先前已求导的表再用 Rayleigh 不等式，源重合时也可用独立变量。按全局转动，
$$
          \tfrac1{4!}\langle z_i^2 z_j^2\bar z_h^4\rangle
                                    \le U_i(h) U_j(h).
$$
置 $h=F+tW$，在左边的非负配对中保留 $i,j$ 各通到 $F,W$ 一次。这些项有总质量 $t^2Q_{ij}$，得到 (3)。

## 内外尺度

取三维最近邻单位球面、[偶周期端点](../../continuity/endpoint.md)，不需 W。用[内外窗](apart.md#从外窗出发后在内盒的访问矩)的 $r,s,g,b,\lambda,W$，取 $F=f/\sqrt{g_r}$。要求 $s/r$ 充分大、$X_s\lesssim s^3g_s$，内端只要求 $b_l\lesssim b_r(r/l)^\rho$ 于 $1\le l\le r$，$3/2<\rho<3$。
记 $u=g_s/g_r,\ v=b_s/b_r$，以下考虑 $v\le u$。各量先在有限偶周期图上读，再取热力学极限，有必要时用上、下极限。对 $i\in Q_r$，
$$
    U_i(F)\lesssim b_r,\qquad
    \tfrac12\langle z_i^2\bar z_F\bar z_W\rangle\asymp b_r\sqrt u,
             \qquad U_i(W)\lesssim b_s .
$$
其中同窗上界及中间的下界如[跨距下界](distant.md#内外磁窗)。中间的上界用[远端在大壳平均 (1)](../twoplane/average.md#结论)，再对 $F$ 的位置平均。后一平均只需 $\rho<3$。取 $t=u^{-1/2}$，(3) 给
$$
                  \sup_{i,j\in Q_r} Q_{ij}\lesssim b_r^2 u .         \tag{4}
$$

给 $1/r\le a\le1$，以 $\Sigma_a$ 表对 $i,j\in Q_r$、$|i-j|_\infty\le ar$ 按 $\lambda_i\lambda_j$ 求和。任取充分大的固定整数 $p$，置 $\theta=(p-2)/(p-1)$、$\sigma=3-\rho-3/p>0$。有
$$
     \Sigma_a D^W\lesssim_p b_r^2 v^\theta a^\sigma,\qquad
     \Sigma_a D^F\lesssim_p b_r^2 a^\sigma .
$$
前一式是[近对合计 (6)](apart.md#按距离合计)，在使用该页 (5) 求和以前没有用 $\rho<2$。后一式同理，胞时间高矩中的两枚普通腿都可能接近时间标记，此时直接用[分离标记的内窗上界](../offdiagonal/window.md#结论)。

将 (2) 的各项按同一批点对 Cauchy，配合 (4) 得
$$
 \boxed{\quad
    \Sigma_a\mathbb E M_i M_j
        \lesssim_p b_r^2\left(
              v^{\theta/2} a^\sigma+
                 \sqrt u\,a^{(3+\sigma)/2}+u a^3\right),
           \qquad \mathbb E M(\lambda)^2\gtrsim b_r^2 u .
       \quad}                                                      \tag{5}
$$
后式由 (1) 及一访下界。特别是 $s/r$ 固定、$r\to\infty$ 时，可令 $a\downarrow0$ 使第一份上界相对第二份趋零，这里 $u$ 在相应序列上须有正下界。若 $u\to0$ 且 $v^\theta=O(u^2)$，则 $a=o(u^{1/(3+\sigma)})$ 仍使该比趋零。

式 (5) 的左边用的是条件磁二点的乘积。若只给出 $B$ 平面的条件二点，再对包含 $X$ 的磁窗作一次 Cauchy，如[单平面方法](apart.md#有限图上保留位置对)，得到的另一份上界可用于全部 $\mathbb E M(\lambda)^2$，因为给定振幅时
$$
       \left(\sum_i\lambda_i u_i v_i\right)^2
                           \le L_A \sum_{ij}\lambda_i\lambda_j
                                              G^A(i,j)v_i v_j .
$$
但这一步对位置系数用正半定性，删除近对以后不保证同一方向。因而 (5) 本身还没有把[原跨距下界](apart.md#结论)推广到 $\rho\ge2$。
