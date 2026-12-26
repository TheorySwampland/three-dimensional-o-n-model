# 真二荷流在两端的增长盒和远端更换

**研究推导，待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$。在[物理流的总变差估计](seam.md)中改用源 $2a-2y$。用 $C$ 表整数荷矩，$G_{av}=C(a-v)$，记
$$
  g_r=G_{0,re_1},\qquad b_r^2=C(2\cdot0-2re_1),\qquad
  d_r=b_r/g_r,\qquad \gamma_r^2=C(3\cdot0-3re_1)\,g_r/b_r^4 .
$$
假设存在[非零全格距磁场极限](../normalization.md)，不预设磁场共形。此时 $g_r,b_r,d_r$ 依次有正规变化指数 $-q,-D_2,-\alpha$，其中 $1<q<D_2\le3/2$，$\alpha=D_2-q>0$，见[真二荷](../pole/harmonic.md)。以下 $|\cdot|$ 取最大范数，所有半径取正整数。先定几何再取自由盒极限。

## 结论

令 $D(i,j)=C(2a-2y+i-j)/C(2a-2y)$，$R=|y-a|$。对小固定 $c_0>0$ 记
$$
 \Gamma(n)=\sup_{t\ge n}\gamma_t,\qquad
 \Theta(n)=\sup_{\substack{r=|v-a|\ge n\\r\le c_0 R}}
                    D(a,v)/b_r .
$$
两上确界均遍历相应位置和尺度。记 $\pi_y^h$ 为该源流在 $a+Q_h$ 内的全部有向次数律，$J_y^h$ 同时读取两端，末端反向并把各自坐标平移到零。取 $a=0$，记 $\widetilde\pi_y^h$ 为 $J_y^h$ 的第二边缘。有固定 $C,M,c>0$，使 $R\ge n,\ |w|\ge n,\ 1\le h\le n/16$ 时
$$
 \boxed{\begin{aligned}
    d_{\rm TV}(J_y^h,\pi_y^h\otimes\widetilde\pi_y^h)
          &\le C(1+h)^M\Gamma(\lceil cn\rceil)^2,\\
    d_{\rm TV}(\pi_y^h,\pi_w^h)
          &\le C(1+h)^M\big[\Gamma(\lceil cn\rceil)+\Theta(n)\big].
 \end{aligned}}                                                     \tag{1}
$$
若另有磁场共形律，则
$$
                   \lim_{n\to\infty}(\Gamma(n)+\Theta(n))=0 .       \tag{2}
$$
因此在使 (1) 右侧趋零的增长盒中，两端整个角流读数趋于同一个二荷单端律的独立积。这里用实际三荷比及相反方向的背景响应度量误差。没有从共形律得出二者消失的幂次。只问固定盒定性收敛时已有[固定局部净二荷词](../pole/fixed.md)，不需加共形律。

## 端点及换位

用[任意跨度换位 (3)](pinned.md#任意跨度的换位)，在固定总正荷上把一枚单位端从 $a$ 移到 $a+Q_{h+1}$ 中任何点，费用至多 $C(1+h)^M$，允许每次使用时增加一个固定指数。这里用[二点逐点下界](../axis/strict.md)。于是将[同背景两组资料 (2)](seam.md#共同背景下的两组资料)中的两界面点各自移回端心，界面点数也用该幂吸收，左式至多为
$$
       C(1+h)^M\,\frac{C(3a-3y)G_{ay}}{C(2a-2y)^2}
                         \lesssim (1+h)^M\Gamma(n)^2 .
$$
末步用[任意整数荷的位置比较](../../embedding/association/harmonic-array.md#全部谐波的同侧比较)及 $g,b$ 的固定倍率比较。事实上未加全列假设时，每个 $j\ge1$ 都有第一步，分式改成同一端距同一方向上的 $(j+1),(j-1)$ 荷矩之积除以 $j$ 荷矩平方。

对第二式，只需比较 $r=|v-a|\le c_0 R$ 时的两端 $v,y$。确实若原两距相差不大，另取同时比二者都远 $2/c_0$ 倍的点，各自与之比较，不必经过一列二进壳。令
$$
 H(i,j)=C(2a-i-j),\quad K(t)=C(2a-2t),\quad
 F(i,j)=C(3a-i-j-y).
$$
以 $2a-v-y$ 作中介，在 $2a-2v$ 与中介、中介与 $2a-2y$ 间各用一次[单迹耦合 (4)](../../xy-threshold/order.md#一条开迹给出的局部耦合)。把入盒点换回 $a$，得
$$
 d_{\rm TV}(\pi_v^h,\pi_y^h)
 \le C(1+h)^M\left[
       \frac{G_{av} F(v,v)}{K(v) H(v,y)}
       +\frac{G_{ay} C(3a-v-2y)}{K(y) H(v,y)}
                            \right].                                \tag{3}
$$
由[一近一远两腿 (1)](../pole/lattice.md#结论)，$H(v,y)\asymp b_r g_R$。第二项至多 $C\Theta(n)$。

## 远端传递保留同点负腿

(3) 第一项至多 $C\Gamma(\lceil cn\rceil)$。具体令 $p_t=a+t e_2,\ q_t=a+2t e_2$，直接在格点上用[三荷的有限远端交换](../virial/third.md#有限远端的望远镜)
$$
 F(i,j)H(p,q)
  \le H(i,j)F(p,q)+ C(3a-i-j-p)H(y,q)
                         + C(3a-i-j-q)H(y,p).
$$
该式亦允许 $i=j$。先取 $i=j=v,\ (p,q)=(p_r,q_r)$， $H(p,q)\gtrsim b_r g_r$，$H(y,p),H(y,q)\lesssim b_r g_R$。对三荷项用[两枚同点负腿 (2)](../virial/third.md#三枚方向任意的负腿)，各至多 $C\Gamma(\lceil cr\rceil)b_r^3$，$c>0$ 充分小固定。这就得到
$$
 \frac{F(v,v)}{K(v)}\le \frac{F(p_r,q_r)}{H(p_r,q_r)}
                 + C\Gamma(\lceil cr\rceil)d_r g_R .
$$
从 $t=r$ 到 $t\asymp R$ 每次倍增，同理每步取 $(i,j)=(p_t,q_t)$、$(p,q)=(p_{2t},q_{2t})$，改用所引文 (1)，三荷项至多 $C\Gamma(\lceil cr\rceil)b_t^2 g_t$。于是一步误差至多 $C\Gamma(\lceil cr\rceil)d_t g_R$。终端同一上界直接除以 $H(p_t,q_t)$ 即可。这些上界只用 $|y-a|=R$，不要求轴向。因为 $d_t$ 有严格负正规变化指数，所用 $t$ 的和满足 $\sum d_t\lesssim d_r$。故
$$
            F(v,v)/K(v)\lesssim \Gamma(\lceil cr\rceil)d_r g_R ,
$$
代回 (3) 即证 (1)。这里把两枚重合远负端先留在较近尺度，若将同一误差直接从内向外用于 (3) 第二项，则会多出完整的壳数和。

## 反方向响应的消失

假设磁场共形。由[排除三荷等号投影](../pole/equality.md#结论)，$\gamma_t\to0$。证明 $\Theta(n)\to0$。若有相反的列，取 $r\to\infty$ 且
$$
                 C(3a-v-2y)\ge c_1 b_r K(y).
$$
$r/R$ 有正下界时，用[两枚同点负腿 (2)](../virial/third.md#三枚方向任意的负腿)立即与 $\gamma_{t}\to0$ 矛盾。故可取 $r/R\to0$。

用[一正一负磁腿的背景极限 (1)](../pole/bridge.md#结论)，其形状变量记为 $p,u$。取子列使 $v/r\to u$，故 $|u|=1$。对任意 $0<|p|\ll1$，
$$
                     L(p,u)\gtrsim c_1 |p|^\alpha .                \tag{4}
$$
确实[裂一枚正腿 (1)](../virial/split.md#单点下界)给
$C(2a+[rp]-v-2y)\gtrsim C(3a-v-2y)/d_{\lfloor r|p|\rfloor}$，此处任意远端方向的用法同[背景极限 (2)](../pole/bridge.md#结论)。除以 $b_R^2 g_r$，先固定 $p$ 再送原列，得 (4)，常数不依赖 $p$。

按所引[背景极限 (1)](../pole/bridge.md#结论)，$L(p,u)$ 正是
$\langle Y(0) Z(p)\bar Z(u)\bar Y(\infty)\rangle$。而[等号投影消失 (1)](../pole/equality.md#结论)给这个读数为 $o(|p|^\alpha)$。若 $u$ 的欧氏长度不为一，先用固定伸缩化为一；所有方向都允许。故 (4) 不可能，证明 (2)。

现在对每个固定盒由 (1) 得 $\pi_y^h$ 直接满足 Cauchy 条件。各极限相容且在立方群下不变。允许先固定任意 $n,h$ 再把 (1) 中的比较远端 $w$ 送到无穷，从而保留 (1) 右侧的确定误差。第二边缘反向后同理，和第一式合并即得联合律的结论。

## 三荷比有可和尾时

只用非零磁场全格距假设，还有
$$
         \Theta(n)\lesssim
              \sum_{l\ge c n}^{\rm dyad}\gamma_l .                 \tag{5}
$$
右边允许无穷，$c$ 可再缩小。沿[一近两远 (3)](../pole/peak.md#一近两远)反向传递负端，记 $T(i,j)=C(3a-v-i-j)$。首先
$$
 \frac{T(y,y)}{K(y)}
     \le \frac{T(p_R,q_R)}{H(p_R,q_R)}
               + C b_r\gamma_{\lfloor c_* R\rfloor}
$$
对充分大的 $R$ 成立，其中 $c_*$ 充分小。确实在上节的交换中把固定负端 $y$ 换成 $v$，其余对取 $(y,y)$ 及 $(p_R,q_R)$，两个三荷项各至多 $C b_R^3\gamma_{\lfloor c_* R\rfloor}$，$H(v,p_R),H(v,q_R)\lesssim b_r g_R$，除以 $K(y)H(p_R,q_R)\gtrsim b_R^3 g_R$。这一初步保留了重合的 $y,y$。

再每次把分离对的尺度 $t$ 减半并取整，至 $t\asymp r$ 为止。同一交换付
$C b_r\gamma_{\lfloor c_* t\rfloor}$，因两个三荷项各至多 $C b_t^2g_t\gamma_{\lfloor c_* t\rfloor}$，其余按 $H(v,p),H(v,q)\lesssim b_r g_t$ 和两个分离对的下界。终端亦由三荷上界。把每个 $\gamma$ 向下取至最近二进半径，只需 $k_3$ 的单调性和 $b,g$ 的固定倍率比较。各二进半径重数有界，给出 (5)。有限小半径按 $\gamma_l>0$ 及 $\Theta(1)<\infty$ 吸收，后者用[反号三荷的上界 (1)](../endpoint/shell.md#经另一端的一访)，其换向及二点比较与远端方向无关。

特别若 $\gamma_t\lesssim t^{-\sigma}$ 于某个 $\sigma>0$，(1)、(5) 给出真二荷流两端在小幂盒中的总变差幂率，无需另加磁场共形。
