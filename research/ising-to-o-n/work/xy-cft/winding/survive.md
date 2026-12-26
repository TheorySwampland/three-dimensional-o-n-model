# 二荷盒和次幂增长迫使普通桥切口的余图保留强响应

**研究推导，待复核。** 三维零场最近邻 XY，$\beta_\chi$ 的全格自由态。不假定全格距极限。沿用[纪录传递](record.md)的 $G,K,X_R,Y_R,g_R,a_R,b_R,A,t,\tau$，距离为最大范数。记 $d_R=b_R/a_R$。普通桥按[逐点损失 (3)](../../embedding/association/three-loss.md#按实际时间展开)带实际时间。给一段桥，记 $T_v$ 为这段在 $v$ 的累计时间，$q_v=1-T_v$，$p_v=\sqrt{q_v}$，余图取边权 $\beta p_u p_v$。置
$$
    F_{wx}(q)=p_w p_x G^p(w,x),\qquad
    U_{wx}(q)=F_{wx}(q)/G(w-x)\in[0,1].
$$
在时刻 $s$ 的切口，$q(s)$ 只扣到该时刻，$I_s$ 是当前位置，桥结束后不再积分。

## 结论

假设 $Y_R=R^{o(1)}$。则有 $p_*>3/2$ 及一组二进半径 $R=2^n$，指标在前缀中的下密度严格为正，满足
$$
          X_r/X_R\lesssim(r/R)^{p_*}\qquad(1\le r\le R).
$$
在这组半径上取 $\epsilon_R\downarrow0$ 足够慢，令
$$
 \begin{gathered}
     J_R=\{x:R\le|x|\le2R\},\qquad
     D_x=\{w:R^{1-\epsilon_R}\le |w|,|w-x|\le R^{1+\epsilon_R}\},
     \\
     N_x=\int\mathbf1_{\{I_s\in D_x,\ U_{I_s x}(q(s))\ge R^{-\epsilon_R}\}}\,ds .
 \end{gathered}
$$
取 $x$ 在 $J_R$ 上均匀，再取 $0\to x$ 的普通桥，则
$$
 \boxed{\qquad
       \mathbb E N_x=R^{3/2+o(1)},\qquad
       \mathbb P\{N_x\ge R^{3/2-\epsilon_R}\}\ge R^{-o(1)} .
 \qquad}                                                            \tag{1}
$$
后一式容许进一步放慢 $\epsilon_R$。将桥改为从 $0$ 到切口位置 $w$ 的**完整普通桥**，读完末次停留后再取余图，记相应的期望为 $\mathbb E_{0w}$。则对每个固定实数 $m\ge1$，
$$
 \boxed{\qquad
      \frac1{|J_R|R^3}\sum_{x\in J_R,\ w\in D_x}
                    \mathbb E_{0w}\big[U_{wx}(q)^m\big]
                          = d_R\, R^{o(1)} .
 \qquad}                                                            \tag{2}
$$
由[相对幂降](../drift/power.md)有 $d_R\lesssim R^{-\delta}$。所以在第二项取任一个 $m>1$ 获得相对第一矩的额外负幂，即可排除这种二荷次幂增长。这里的取样为普通桥，余图中只看一枚普通二点。尚未证明这样的额外负幂。

## 给外纪录配一枚稍小的内纪录

由[前缀增长 (2)](../drift/record.md#全部前缀)，可取 $p_*>3/2$ 使
$\max_{j\le n}(\log_2 X_{2^j}-p_* j)\ge c n$ 对所有充分大 $n$ 成立。每步增长有常数上界，故刷新纪录的指标有正下密度。在纪录上由[纪录传递 (1)、(5)](record.md)有
$$
 g_R\asymp a_R,\qquad A_R\asymp b_R=R^{-3/2+o(1)},\qquad
             t_R\asymp\tau_R=R^{3/2+o(1)}/X_R .
$$
可丢掉零密度的一部分纪录，使余下每个纪录 $R$ 有更早纪录 $L$ 满足
$$
                 L=R^{1-o(1)},\qquad L/R\to0,\qquad t_R/\tau_L\to0. \tag{3}
$$
事实上在指标块 $N\le n<2N$ 上取整数 $h\to\infty$，$h=o(N)$，使 $h$ 远大于上述各 $o(1)$ 幂在 $[N/2,2N]$ 的纪录上的对数误差。取 $H=\lceil\sqrt{Nh}\rceil$。若在 $[n-H,n-h]$ 内找不到早先纪录，则这段落在长至少 $H-h$ 的纪录间隙中，$n$ 在该间隙右端以后的 $h+1$ 个位置内。例外数为 $O((1+N/(H-h))(h+1))=o(N)$。取二进指标块拼接即可。余下的指标用 $X_L/X_R\lesssim(L/R)^{p_*}$ 得 (3)。

以下只用这些 $R,L$。所有半径均有
$$
                    A(v)\le (1+|v|)^{-3/2+o(1)}                     \tag{4}
$$
在无穷远成立。确实[一访平方和比较](../../xy-threshold/dormant/residence.md#结论)及位置比较给 $A(v)^2\lesssim (1+|v|)^{-3}Y_{1+|v|}$，亦可用[多标记上界](../../embedding/association/residence-power.md)直接得到。

## 单点损失保留切口的响应

另取 $j$ 在 $S_L=\{j:L/8\le |j|\le L/4\}$ 上均匀，独立于 $x$ 和桥。写 $F_{j\infty}$ 为[一荷远腿](../../embedding/association/three-loss.md#按实际时间展开)。在 $0\to x$ 桥上，$F_{j\infty}(q(s))$ 初值一，沿时间不增。其期望末值至多为 $a_{0+j-x}/G(x)$，其中 $a$ 带荷表下标时表示一荷系数。由[有限普通链 (1)、(4)](../../embedding/association/finite-loss.md#平均窗口)和 (3)，
$$
 \begin{aligned}
  1-o(1)&\le
       \mathbb E_{x,j}\sum_w d_w(x,j)/G(x),\\
  d_w(x,j)&=G(x)\mathbb E_{0x}\!\int
                  \mathbf1_{\{I_s=w\}}\partial_{q_w}F_{j\infty}(q(s))\,ds
        \lesssim G(w-x)A(w)A(w-j).
 \end{aligned}                                                       \tag{5}
$$
这里 $\mathbb E_{x,j}$ 只平均两枚位置。需要 (5) 的两个细化。

* 在积分内额外限制 $U_{wx}(q(s))/p_w(s)\le u$，$0<u\le1$，则 (5) 第二行的上界可再乘 $u$。事实上[切口公式与补回端点 (3)–(6)](../../embedding/association/three-loss.md#同图内再放两枚荷)先给
$$
  G(w)\mathbb E_{0w}
    [\mathbf1_{\{U_{wx}/p_w\le u\}} F_{wx}(q)\partial_{q_w}F_{j\infty}(q)] .
$$
该处将 $F_{wx}$ 放大为 $p_w G(w-x)$ 的一步，现在只须放大为 $u p_w G(w-x)$，其余完全相同。异根时用[不同根的一次损失 (2)](../../embedding/association/three-shell.md#不同根的一次损失)的合并。以下这个细化只在 $w\notin\{0,j,x\}$ 使用。
* 当 $w\ne j$，有
$$
                 0\le\partial_{q_w}F_{j\infty}(q)
                               \le C A(w-j)/p_w .                  \tag{6}
$$
由同一键导数上界，在有限远点 $b$ 时各项至多付 $C c^p(w+v-j-b)/p_w$，其中 $v\sim w$。用 Ginibre 放回未削弱边权，再按[邻点移荷 (3)](../../embedding/energy.md#有界电荷的局部换位)把 $v$ 移到 $w$，除以 $G(b)$ 送远即得。

## 只取宏观位置

暂取任意固定的 $0<\epsilon<1/4$ 代替 $\epsilon_R$。有
$$
 \begin{aligned}
  \mathbb E_j A(w-j)&\lesssim L^{-3/2+o(1)}=R^{-3/2+o(1)},\\
  \mathbb E_x G(w-x)/g_R&\lesssim h_R(w):=\min(1,R/(1+|w|)).
 \end{aligned}                                                       \tag{7}
$$
第一项按 (4) 求和，第二项见[有限普通链的平均窗口](../../embedding/association/finite-loss.md#平均窗口)。故 (5) 的上界除以 $G(x)\asymp g_R$ 后全和为 $R^{o(1)}$ 或更小。具体地在 $|w|\le 4R$ 用 (4)、(7)，外部在半径 $r$ 的倍壳上用 $A(w),A(w-j)\le r^{-3/2+o(1)}$ 及 $h_R\lesssim R/r$ 求和。特别 $|w|>R^{1+\epsilon}/2$ 的部分是 $o(1)$。在 $|w|<R^{1-\epsilon}$ 处，用 (7) 及 (4) 的盒和同样得到 $o(1)$。在 $|w-x|<R^{1-\epsilon}$ 处，$|w|\asymp R$，用 $A(w)\le R^{-3/2+o(1)}$ 和 (7) 的第一项，再对 $w$ 用 $X_{R^{1-\epsilon}}/g_R\lesssim R^{3-\epsilon p_*}$。故可只留 $w\in D_x$。$w=j$ 的项对 $x$ 平均至多 $C A(j)=o(1)$，也可删去。

由 (5) 的第一个细化，还可删去 $U_{wx}/p_w\le R^{-\epsilon/2}$ 的部分。再删去 $p_w\le R^{-\epsilon/2}$ 时，按 (6) 每个被访点的总时间积分至多 $2 C R^{-\epsilon/2} A(w-j)$，因为 $dq_w=-ds$ 于该点。这里先把 $D_x$ 的外半径缩至 $R^{1+\epsilon/8}$，上面的远尾上界仍为 $o(1)$。由[一访公式](../../switch/visit/ordinary.md#一访与二访)和[异根上界 (1)](../../embedding/association/three-shell.md#不同根的一次损失)，
$$
 \Pr_{0x}(w\text{ 被访})
    = H_{0x}(w)/G(x)
    \le [A(w)G(w-x)+A(w-x)G(w)]/G(x).
$$
半径 $4R$ 内对 $x$ 平均，按 (7) 及 $\mathbb E_x A(w-x)\lesssim R^{-3/2+o(1)}$，求和得 $R^{3/2+o(1)}$ 的上界。外部每个半径 $r$ 的倍壳给 $O(Rr^{1/2+o(1)})$，故总平均至多 $R^{3/2+\epsilon/16+o(1)}$。这与 (7) 第一项相乘，再付 $R^{-\epsilon/2}$，确为 $o(1)$。

余下的 $U_{wx}$ 至少为 $R^{-\epsilon}$，且 (6) 的上界对 $j$ 平均至多 $R^{-3/2+\epsilon/2+o(1)}$。代入 (5)，得
$$
                 \mathbb E N_x\ge R^{3/2-\epsilon/2-o(1)} .
$$
放回原外半径只增加左侧。令 $\epsilon\downarrow0$ 作对角选取，得到 (1) 的期望下界。上界用刚才的访问数估计，在外半径 $R^{1+o(1)}$ 上即可。

## 读完切口及时间的尾部

对任意固定 $m\ge1$，切口的同一分解给
$$
  \mathbb E_{0x}\!\int\mathbf1_{\{I_s=w\}} U_{wx}(q(s))^{m-1}ds
    =\frac{G(w)G(w-x)}{G(x)}\mathbb E_{0w} U_{wx}(q)^m .
$$
在 $D_x$ 内右边的前因子至多 $g_R R^{o(1)}$，用纪录处的内向比较与轴值单调性。故 (1) 的期望下界及 $b_R=R^{-3/2+o(1)}$ 给出 (2) 的下界。为得上界，只需 $m=1$。由[完整桥的第二根腿](../../embedding/association/jensen.md#一次削弱的代价)及[三点三角](../drift/cone.md#小锥和两端)，
$$
      \mathbb E_{0w} U_{wx}(q)
          = H_{0x}(w)/(2G(w)G(w-x))
          \le [t(w)+t(w-x)]/2 .
$$
对所有 $|v|=R^{1+o(1)}$，即使其略大于 $R$ 而 $G(v)$ 可能偏小，也有
$$
                           t(v)\le d_R R^{o(1)} .                    \tag{8}
$$
事实上在[小锥与原图的多标记 (3)–(5)](../drift/cone.md)取 $s=R^{1-\zeta}$，$\zeta>0$ 任意小且固定。$s\ll |v|/\log^2 |v|$ 保证[二点相对平移 (7)](../stress/mass.md#二点相对平移)适用。锥内 $G(y)\gtrsim g_R$，$A(y)\le s^{-3/2+o(1)}$。因此该处 (5) 的分母 $a_s$ 可改用 $g_R$，分子 $\mathcal B_\rho(s)\le s^{-3/2+o(1)}$。给标记取任意大的固定阶 $k$，用 $G(v)\gtrsim |v|^{-2}$ 后得到
$$
              t(v)\lesssim_k R^{2/k+o(1)} s^{-3/2}/g_R .
$$
先放大 $k$，再令 $\zeta\downarrow0$，由 $d_R=R^{-3/2+o(1)}/g_R$ 即得 (8)。故 (2) 的上界也成立。

最后给出 (1) 的概率界。固定任意大奇数 $k$，有
$$
    \mathbb E_{0x}\left(\sum_{w\in D_x} T_w\right)^k
                         \le R^{3k/2+2+o(1)} .                      \tag{9}
$$
先取 $k$ 个互距至少 $l$ 的点，$1\le l\le R^{1-\epsilon_R}/2$。由[实际时间的奇矩 (2)](../../embedding/association/harmonic-bridge.md#保留两根普通腿)，对这些点的 $\prod T_w$ 求均值，只需估计带 $k$ 枚二荷和两根普通腿的磁矩除以 $G(x)$。同[小锥的原图 (4)](../drift/cone.md#原图只付一次远腿损失)，每枚二荷只付 $C_k\mathcal B_\rho(l)\le l^{-3/2}R^{o(1)}$，两根普通腿取常数，$1/G(x)\lesssim R^2$。尤其不要求最外半径为纪录。

把 $D_x$ 分入 $R^{o(1)}$ 个边长至多 $R^{1-\epsilon_R}/2$ 的方格。在每格内用[按质量抽点的分格](../../embedding/association/residence-power.md#选择阶数后分格)。具体地，边长 $r$ 的格内以各点 $T_w$ 为权抽取 $k$ 点。若至少一半概率有点对相距小于 $r/H$，则有一枚边长 $r/H$ 的子格占固定正比例的总权，所以本格总权的 $k$ 次幂至多为所有子格对应和乘 $C_k$。否则代入上面的分离矩界。取固定大二次幂 $H$，逐级缩小，所有边长 $r$ 的格在后种情形的矩贡献总计至多
$$
          C_{k,H} R^{3+2+o(1)}r^{3k/2-3}.
$$
取 $\log_H C_k<3k/2-3$，底层用 $T_w\le1$。向上求和得 (9)，最外各格合并只付 $R^{o(1)}$。期望下界的半数以上须来自 $N_x$ 超过其期望一半的事件，故 Hölder 给概率至少为 $R^{-2/(k-1)-o(1)}$。$k$ 任意大，即为 (1) 的结论。

这个必要条件把问题转成切口的响应分布。在 (2) 的尺度上，若只读完整桥后余图的一阶均值，它已经有严格幂降。还须知道这一均值中有多少来自保持接近原图量级的桥。
