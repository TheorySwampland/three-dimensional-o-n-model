# 零场下离开大邻域后的晚回访

**研究推导，待复核。** 采用[稀疏尺度的首次离盒](shell.md)的全部条件，特别 $N\ge3$、W、牛顿平台及 $1<\rho<3/2$。$f,g$ 是固定非负光滑紧支普通窗，$V$ 是固定有界闭盒。对原始零场真实桥 $\mu_{fg}$，按实际时间除以 $m_R$ 得 $s,I_s,T$。取最大范数，令
$$
    B_{r,\Lambda}=
      \int_0^T\mathbf1_V(I_s)\,ds
        \int_s^T
             \mathbf1_{\{|I_u-I_s|_\infty\le r\}}
             \mathbf1_{\{\sup_{s\le w\le u}|I_w-I_s|_\infty>
                                               \Lambda r\}}\,du .
$$
这里第二个指示读实际格步，允许中间远处的停留任意短。则
$$
 \boxed{\qquad
       \lim_{\Lambda\to\infty}\limsup_{r\downarrow0}\limsup_R
                    r^{-2}\int B_{r,\Lambda}\,d\mu_{fg}=0 .
       \qquad}                                                       \tag{1}
$$
先固定 $\Lambda,r$ 才取格距。反读同样成立。由单调性，也可将 $\Lambda$ 换成任意随 $r\downarrow0$ 发散的数。这个量级用的是一枚位置固定到半径 $r$ 的相邻时间，其全程二访积分的自然大小为 $r^2$。

## 所用的三次有序估计

给定切口 $s$，令 $Z_r(s)=\int_s^T\mathbf1_{\{|I_u-I_s|_\infty\le r\}}\,du$。对小的固定 $r$，
$$
         \limsup_R\int\mathbf1_V(I_s) Z_r(s)^2d\mathfrak Q^0_{fg}
                                       \le C r^4 .                  \tag{2}
$$
若另有 $\ell\ge 4r$ 且 $\ell\le1$，以 $C_1$ 为固定正数，则
$$
 \begin{aligned}
     \limsup_R\int d\mu_{fg}\int_{s<w<u<T}
        &\mathbf1_V(I_s)
          \mathbf1_{\{|I_w-I_s|_\infty\le C_1\ell\}}
          \mathbf1_{\{|I_u-I_s|_\infty\le r\}}\,
                         ds\,dw\,du
                                  \le C_{C_1}\ell r^3 .            \tag{3}
 \end{aligned}
$$
关键在 (3) 中近点是第一次、第三次，不能只保留无序三次总矩。

证明时放大首末两窗为同一个光滑非负窗 $h\ge f,g$。在三个标记位置 $x,y,z$ 上，$N\ge4$ 时[逐次使用不同颜色](../tensor/palette.md#更多交替颜色)给依次经过 $x,y,z$ 的密度至多
$$
                     C\,G(x-y)G(y-z).
$$
$N=3$ 时用[实际时间第三阶 (5)](../tensor/color.md#保留访问次序)与[三色读法](../tensor/palette.md#只用两族取得三次的最小误差)。在 $1<\rho<3/2$ 由[全色磁链](../polar/all.md#恢复全部含磁腿的词)直接给该处的 $B_y$ 为
$\alpha^3(G*h)(x)G(x-y)G(y-z)(G*h)(z)$。另有一项至多
$$
       C\min\{G(x-y)^2,G(y-z)^2,G(x-z)^2\}
                      \le C G(x-y)G(y-z)
$$
因为 $J_j$ 有界，$K\le4\alpha^2 G^2$。依次积分 $y$ 得
$$
     \int_{|y-x|_\infty\le C_1\ell}
            G(x-y)G(y-z)\,dy\lesssim_{C_1}\ell ,
                        \qquad |z-x|_\infty\le r\le\ell ,
$$
只用两个平方核的局部行和及 Cauchy。再积 $z$ 即得 (3)。取两次都在 $r$ 内，两个时间再排序，就得 (2)。

以上位置域没有对角质量遗漏。可先在互离处作三访比较，再用[实际时间小胞高矩](../offdiagonal/separate.md#用途和近对)迫近；可积纪录也满足那里的宽纪录。具体地，任两枚同胞的时间积受最大胞时间乘紧集总时间控制，另乘第三枚的总时间，用更高次矩和 Hölder。邻胞只多固定重数。边界零体积的窗口由分离测度的密度逼近。

## 在中间尺度付一次正时间

任取 $\epsilon>0$，由[首次离盒 (1)](shell.md#零场下从一个典型切口首次走出小盒所需的时间)取 $\delta,J,\eta,\ell_*$。令 $B\ge4$。对充分大的 $\Lambda$ 及随后充分小的 $r$，选出 $J$ 个二进长度
$$
        Br\le\ell_J<\cdots<\ell_1\le
                   \min(\ell_*,\Lambda r/4),\qquad
                      \ell_{j+1}\le\eta\ell_j .
$$
所有级都失败的切口对 (1) 中归一积分的贡献上极限，由 (2) 和 Cauchy 至多 $C\sqrt\epsilon$。

其余切口取任一成功级 $j$。若一对 $s,u$ 被 $B_{r,\Lambda}$ 计数，则从 $s$ 正向到 $u$ 以前必已离开该级胞心半径 $2\ell_j$ 的盒。该次出盒以前至少已有 $\delta\ell_j^2$ 时间，而且其位置距 $I_s$ 至多 $3\ell_j$。可将这整个时间段插入 $s,u$ 之间作为 $w$。在 (3) 取 $C_1=3$，除以 $\delta\ell_j^2$ 后求和，便得
$$
       \limsup_R r^{-2}\int B_{r,\Lambda}\,d\mu_{fg}
            \le C\sqrt\epsilon+
                   \frac C\delta\sum_{j=1}^J\frac r{\ell_j}
            \le C\sqrt\epsilon+\frac C{\delta B(1-\eta)} .
$$
先送 $\Lambda$ 和 $r$ 至 (1) 指定的极限，再送 $B\to\infty$ 和 $\epsilon\downarrow0$。这里对真正远离的部分只用了格步的命中，没有用远处停留本身作下界。

## 以牛顿奇性加权

同样有
$$
   \lim_{\Lambda\to\infty}\limsup_{r\downarrow0}\limsup_R
      \frac1r\int d\mu_{fg}\int_{s<u<T}
            \frac{\mathbf1_{\{0<|I_u-I_s|_\infty\le r\}}
                   \mathbf1_V(I_s)
                   \mathbf1_{\{\sup_{[s,u]}|I_w-I_s|_\infty>\Lambda r\}}}
                 {|I_u-I_s|_\infty\vee a r}\,ds\,du=0
                                      \qquad(a>0).
$$
也可在格距上极限之后再令 $a\downarrow0$，放在 $r\downarrow0$ 以前。事实上在每个固定小环上使用 (1) 的证明，分成半径 $2^{-j}r$ 的环，超过 $\Lambda r$ 的事件都蕴含超过 $\Lambda 2^{-j}r$。固定 $a$ 时可先只取有限个环，余下的尾先用无事件的二访界 $C(2^{-j}r)^2$。再去截断时，按各环的费用除以 $r$ 后至多 $C2^{-j}$，可作支配收敛。这里保留了取限次序，没有在格距以前直接放入无截断的同点奇核。

(1) 是按两枚时间计的回访结论，尚不把任意真实步列到点的概率和球内时间的正比例下界等同。
