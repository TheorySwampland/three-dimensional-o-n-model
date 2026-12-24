# 在同一张条件圆周图上合用两种二访

**研究推导，待复核。** 采用[两次角访问](visit.md)的模型、非负磁窗、周期端点 $\beta_*$ 和同一二荷纪录条件，任意固定有限 $N\ge3$。把该文 (1) 加强为
$$
   \boxed{\qquad
   1-\tfrac13\langle X_f^4\rangle
       \ \gtrsim\ \frac{b_R^2}{g_R}
         \left(\frac{R^3 g_R^2}{\log^{23/14}(2R)}\right)^{7/38}.
         \qquad}                                                     \tag{1}
$$
在 $b_R,g_R=R^{-1+o(1)}$ 的纪录上给 $R^{-31/38+o(1)}$。仍未排除高斯子列。此处不作 $\beta_*$ 与有序阈值的等同。

前文 (5) 使用了双副本角开迹的访问概率作为上界。这个替换在从远端回到同一位置的多条路上可能有损。这里另外保留单副本普通开迹的一访，对一次普通二访得到的两个方向分别估计。两个方向都强时可用三荷矩。只知道有一个方向足够强时，先在同一个起点集合中找出大量首尾相续的两个有向对，再用三荷矩。

## 固定全部平面外坐标

沿用[前文有限图](visit.md#一张有限图上的费用)的 $D,n,g,h,f$ 和角核 $a_{ik}$。写 $F=z_f=\sum f_i\lambda_i w_i$，帽子是固定平面外坐标后的圆周均值。重列
$$
 \begin{gathered}
 V=\widehat{|F|^2},\qquad m_i=\widehat{w_i\bar F},\qquad
 H_{ik}=\widehat{w_i^2\bar w_k\bar F},\qquad
 Q'_{ik}=\widehat{w_i w_k\bar F^2},\qquad I'_i=Q'_{ii},\\
 k_{ir}=\widehat{w_i^2\bar w_r^2},\qquad
 d_{ir}=\widehat{w_i^3\bar w_r^3},\qquad
 B_i=\sum_{r\in D}d_{ir},\qquad \bar B=\frac1n\sum_{i\in D}\mathbb E B_i .
 \end{gathered}
$$
下标 $k$ 仍可作点，$k_{ir}$ 专指二荷核。由[双角 Gram 比较](../elliptic/forecast/gram.md#两份角度)在荷差 $i-r$ 上先取两份一荷、再取二荷与一荷，以及[拆点](../../switch/identity.md#拆点与一次访问)，有
$$
      a_{ir}^4\le k_{ir}\le a_{ir}^2,\qquad
             d_{ir}\ge k_{ir}^2 a_{ir}\ge\max(a_{ir}^9,k_{ir}^{5/2}).
                                                                    \tag{2}
$$
令
$$
 A_{ij}=\frac{f_j\lambda_j H_{ij}}{I'_i},\quad
 p_{ij}=\frac{m_i a_{ij}}{m_j},\quad
 t_{ij}=\frac{H_{ij}}{m_j},\quad
 L_i^2=\frac{V I'_i}{m_i^4}.
$$
前文给 $\sum_j A_{ij}=1$（全图求和），$0<t_{ij}\le p_{ij}\le1$，$L_i\ge1$。给定 $j$，$t_{ij}$ 和 $p_{ij}$ 分别是从 $j$ 到窗 $f\lambda$ 的普通开迹和双副本角开迹访问 $i$ 的概率，两份桥都以 $m_j$ 归一。

## 两条带背景的三角式

记 $C(2k-i-j)=\widehat{w_k^2\bar w_i\bar w_j}$。有
$$
 \begin{aligned}
      H_{ik} Q'_{ik}&\le4 I'_i m_i,\\
      C(2k-i-j)m_k&\le2(H_{ki}a_{kj}+H_{kj}a_{ki}).
 \end{aligned}                                                       \tag{3}
$$
给角图加鬼点 $*$，乘 $\exp(2u\Re(w_*\bar F))$。插入 $r$ 枚 $-\!*$ 的最低项是把它们换成 $\bar F^r$，再乘 $u^r/r!$。第一式在背景 $+i-*$ 上给出四标签 $+i,+k,-k,-*$，应用[带背景三角式 (1)](../../large-charge/labelexchange.md#三角不等式)。三组对应乘积的最低项去掉 $u^3/2$ 后是 $H_{ik}Q'_{ik},I'_i m_i,I'_i m_i$，取平方即可。第二式取背景 $+k$ 及四标签 $+k,-i,-j,-*$。同点相反号可以消去，此处是单位圆周。

## 在一份固定起点集合中计数

固定 $j\in D$，考虑任意非空 $E\subset D$，其中各点同时满足
$$
    s\le m_i<2s,\qquad L\le L_i<2L,\qquad
    p/2<p_{ij}\le p,\qquad t/2<t_{ij}\le t ,
               \qquad 0<t\le p\le1,\quad L\ge1 .
$$
取 $\ell=\log(2/t)$。将证明
$$
 \boxed{\begin{split}
    \sum_{i\in E}\frac1{B_i}
       &\lesssim M+D_*,\\
    M&=\min\{p^{-9},\,\ell L^2 p^5 t^{-10}\},\\
    D_*&=\min\{p^{-9},\,\ell^{45/26} L^{30/13} t^{-75/13}\}.
 \end{split}}                                                       \tag{4}
$$
先取任意支在 $E$ 的概率表 $\mu$，用 $\langle\cdot\rangle_\mu$ 表示所有自由点下标按 $\mu$ 独立平均，$j$ 不平均。令
$$
       A=\langle a_{ik}\rangle_\mu,\quad K=\langle k_{ik}\rangle_\mu,
            \quad B=\langle d_{ik}\rangle_\mu .
$$
由[双副本二访](visit.md#哪些起点能有较大的返回概率)和 (2)，
$$
    A\gtrsim p,\qquad K\gtrsim p^4,\qquad B\gtrsim p^9,\qquad
       A\le B^{1/9},\quad K\le B^{2/5}.                              \tag{5}
$$
只要证明 $1/B\lesssim M+D_*$，取 $\mu_i$ 正比于 $1/B_i$，用 $2\mu_i\mu_k\le\mu_i^2+\mu_k^2$ 即得 (4)。

对另一份普通桥，写 $y_{ik}=H_{ik}/s\le2a_{ik}$。有
$$
   t^2\lesssim
       K+p\sqrt K+p\left\langle\frac{y_{ik}y_{ki}}{a_{ik}}\right\rangle_\mu
                       +t\langle y_{ik}\rangle_\mu .                 \tag{6}
$$
确实，对 $\mu$ 加权的访问数取二阶矩，用[普通开迹二访 (1)](../../switch/visit/ordinary.md#一访与二访)上控为
$2\langle\widehat{w_i^2\bar w_k^2 w_j\bar F}\rangle_\mu/m_j$。由[背景六点式 (2)](../../large-charge/labelexchange.md#三角不等式)和普通四点比较，
$$
    a_{ik}\widehat{w_i^2\bar w_k^2 w_j\bar F}
       \lesssim k_{ik}(a_{ik} m_j+a_{kj}m_i)
                              +H_{ik} C(2k-i-j).
$$
除以 $a_{ik}m_j$。第一项用 $a_{kj}m_i\lesssim p m_j$、$k_{ik}/a_{ik}\le\sqrt{k_{ik}}$。第二项用 (3) 第二式和 $H_{kj}\le t m_j$。平均得 (6)。

## 两个方向都强

置 $J_{ik}=\widehat{w_i^3\bar w_k^3|F|^2}$。双角 Gram 式用于 $2i-k-x$ 与 $2k-i-y$，对 $x,y$ 带回窗权作 Cauchy，得
$$
       H_{ik}^2 H_{ki}^2\le Q'_{ik} J_{ik}.
$$
由 (3) 第一式，$Q'_{ik}\lesssim L^2 s^4/(V\max(y_{ik},y_{ki}))$。令 $W_{ik}=y_{ik}y_{ki}/a_{ik}$。因 $W_{ik}\le4a_{ik}$ 且 $W_{ik}\le2\max(y_{ik},y_{ki})$，
$$
         W_{ik}^5\lesssim L^2 J_{ik}/V .
$$
记 $Z_q=\sum_i\mu_i w_i^q$，则 $\widehat{|Z_1|^2}=A,\widehat{|Z_2|^2}=K,\widehat{|Z_3|^2}=B$。由 $|Z_3|\le1$、(5) 及普通磁矩上界，
$$
    \langle J_{ik}\rangle_\mu=\widehat{|Z_3|^2|F|^2}
                      \lesssim B V\ell .
$$
具体地，圆周图上 $\widehat{|F|^{2r}}\le r! V^r$，见[多荷配对](../discovery/charge.md#带重数的两端)。取整数 $r\ge2$ 且 $r\asymp1+\ell$，Hölder 给 $B^{1-1/r}rV\lesssim BV\ell$。

若 (6) 右边前三项之和至少是 $t^2$ 的某个固定小倍数，则 $1/B\lesssim M$。对 $K$ 或 $p\sqrt K$ 达到该量级的情形，用 $B\ge K^{5/2}$ 及 $t\le p$ 即可。对第三项用刚才的五次幂界和 (5)。

## 只知道一个方向强

记 (6) 中省略的常数为 $C$。设在原 $\mu$ 下前三项之和小于 $t^2/(64C)$。在任一 $\mu$ 质量至少 $1/4$ 的子集上把 $\mu$ 限制并重新归一化，前三项之和至多放大十六倍。故在每个这样的子集上有 $\langle y_{ik}\rangle\ge c t$，其中 $c>0$ 为绝对常数。

于是原表中 $\sum_l\mu_l y_{kl}<ct/8$ 的 $k$ 的质量小于 $1/4$，否则取这批点自身为子集便矛盾。入向和 $\sum_i\mu_i y_{ik}$ 同理。因此存在绝对常数 $\eta>0$ 使
$$
    \left\langle 1_{\{y_{ik}\ge\eta t\}} H_{ik} H_{kl}
                            \right\rangle_\mu\gtrsim s^2 t^2 .       \tag{7}
$$
这里 $i,k,l$ 仍独立取自 $\mu$。下面将 (7) 中的有向对合并。令
$$
       P_{ikl}=\widehat{w_i^2 w_k\bar w_l\bar F^2},\qquad
       R_{ikl}=\widehat{w_i^2\bar w_k^3 w_l |F|^2}.
$$
同样对两根窗腿用双角 Gram 式，得到 $H_{ik}^2 H_{kl}^2\le P_{ikl} R_{ikl}$。对 $P_{ikl}$ 用[同点两腿抽取 (5)](../../large-charge/labelexchange.md#同一双荷的两根必须一起抽)，
$$
        P_{ikl}\lesssim I'_i a_{kl}+H_{il}Q'_{ik}.
$$
在 $y_{ik}\ge\eta t$ 处用 (3) 第一式，故
$$
     \left\langle 1_{\{y_{ik}\ge\eta t\}}P_{ikl}\right\rangle_\mu
                   \lesssim \frac{L^2 s^4 A}{V t}.
$$
另一方面，
$$
 \begin{aligned}
     \langle R_{ikl}\rangle_\mu
        &=\widehat{Z_2\bar Z_3 Z_1|F|^2}\\
        &\le \sqrt B\left(\widehat{|Z_2|^2 |Z_1|^2|F|^4}\right)^{1/2}
            \lesssim \sqrt{B K A}\,V\ell^{3/2}.
 \end{aligned}
$$
末步仍用上述整数 $r$，对三个因子按 $r/(r-1),2r,2r$ 作 Hölder。因 $|Z_2|\le1$ 且 $K\gtrsim p^4$，首因子付 $K^{1-1/r}\lesssim K$，后两项付 $O(r A)$ 和 $O(r^2 V^2)$。

对 (7) 用 Cauchy，合并两个上界并消去 $s^4$，
$$
      t^5\lesssim L^2\ell^{3/2} A^{3/2}\sqrt{B K}
                  \le L^2\ell^{3/2} B^{13/15}.
$$
这和 (5) 给 $1/B\lesssim D_*$，从而完成 (4)。

## 分组求和

回到[前文的旋转代价](visit.md#两种单访) $T_{ij}=U_{ij}^2/Q_{ij}$。保留 $t_{ij}$ 与 $L_i$ 后，前文 (5) 直接给
$$
      T_{ij}\le\min\left\{
         \frac{\lambda_i^3 m_i}{f_j} A_{ij} t_{ij},
         \frac{V a_{ij} t_{ij}^2}{m_i^2 p_{ij} L_i^2}
                    \right\}.                                      \tag{8}
$$
在 $D^2$ 按 (4) 的四个条件分组，$s=x\sqrt g$，$x,L,p,t$ 均取二的整数次幂。每组对每个 $j$ 给一份 $E_j$。对 (8) 求和再取期望，除以 $n^2g$，所得记 $S(x,t,p,L)$。置 $\Gamma=(\bar B/(ng^2))^{1/2}$。

先由 (4)、$\sum_{i,j\in D}a_{ij}^9/B_i\le n$ 和 Hölder，
$$
       \sum_j\sum_{i\in E_j}\frac{a_{ij}}{B_i}
                         \lesssim n(M+D_*)^{8/9}.
$$
对 (8) 两式取几何平均。在第一项放 $B_i$、第二项放 $1/B_i$，如[前文合并两份代价](visit.md#合并两份代价)用 Cauchy，即得
$$
  S(x,t,p,L)\lesssim
      \Gamma x^{-1/2} t^{3/2}p^{-1/2}L^{-1}
                        (M^{4/9}+D_*^{4/9}).
$$
只用 (8) 第一项的行和，又有 $\sum_{p,L} S(x,t,p,L)\lesssim t\min(x,1)$。

对含 $M$ 的项，$L^{-1}M^{4/9}$ 的两条幂斜率都严格为负，先对 $L\ge1$ 求和只需取 $L=1$。再对 $p$ 在两条幂的交点 $p=t^{5/7}\ell^{-1/14}$ 两侧求和，得到
$$
  \sum_{p,L}t^{3/2}p^{-1/2} L^{-1} M^{4/9}
                  \lesssim t^{-12/7}\ell^{9/28}.
$$
对 $D_*$，关于 $L$ 的两条斜率为 $-1,1/39$，交点 $L=p^{-39/10}\ell^{-3/4}t^{5/2}$，放大到所有二进 $L$ 求和亦可。故
$$
  \sum_{p,L}t^{3/2}p^{-1/2} L^{-1} D_*^{4/9}
        \lesssim\sum_{p\ge t}t^{-1}p^{-3/5}\ell^{3/4}
        \lesssim t^{-8/5}\ell^{3/4}\lesssim t^{-12/7}\ell^{9/28}.
$$
在三维的应用中 $n\asymp R^3$。对 $t<R^{-2}$，不分其它组直接用行和，总计 $O(R^{-2})$。其余 $t$ 用 $\ell\lesssim\log(2R)$，在
$$
  \min\left\{ t\min(x,1),\
         \Gamma\log^{9/28}(2R)\,x^{-1/2}t^{-12/7}\right\}
$$
的交点两侧求和，得到 $O((\Gamma\log^{9/28}(2R))^{7/19} x^{-7/38}\min(x,1)^{12/19})$。对 $x$ 可和。前文 (7) 的三荷估计直接给 $\bar B\lesssim\log(2R)$，且 $\bar B\ge1$，$g=g_R\lesssim R^{-1}$。于是
$$
     \frac1{n^2g}\mathbb E\sum_{ij\in D} T_{ij}
        \lesssim \left(\frac{\log^{23/14}(2R)}{n g^2}\right)^{7/38}.
$$
按[前文最后一节](visit.md#三荷与三维)取内盒、用前文 (2) 并取周期极限，即得 (1)。
