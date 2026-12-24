# 亲和度给任意指定配对的线性误差

**研究推导，待复核。** 任意有限零场铁磁球面图、固定整数 $N\ge2$，实色 $X=\sqrt2\,s^1$，$V(a,b)=\langle X_a X_b\rangle$。取非负窗 $f,w$，
$$
 V(f,f)=1,\quad W=V(w,f)>0,\quad
 d=1-\tfrac13\langle X_f^4\rangle,\quad
 \delta=1-\frac{\langle X_w X_f^3\rangle}{3W}\in[0,\sqrt d] .
$$
指定配对表 $P$ 的[普通桥测度](../traceaxis/active.md#普通链的绝对时间)记作 $\Pi_P$，只除一次原图真空配分。余图 $q$ 含实际剩余平方半径，$V_q=V_q(f,f)$，
$d_q=V_q^2-\langle X_f^4\rangle_q/3$。$X_f$ 在带下标 $q$ 的期望里含余图半径。以下不需要 $W$ 的下界。

## 结论

$P$ 含 $k\ge1$ 对，非负端窗，令 $\prod_P V=\prod_{(a,b)\in P}V(a,b)$。

* 全部端都在 $[0,f]$ 时，
  $$
                  \big|\|\Pi_P\|-\prod_P V\big|\le C_k\,d .
                                                                    \tag{1}
  $$
* 只有一根端窗改为任意 $w$ 时，
  $$
                  \big|\|\Pi_P\|-\prod_P V\big|\le C_k W\sqrt d .
                                                                    \tag{2}
  $$
* 对任意实窗 $|g|,|h|\le f$，有
  $$
      \int\big[(V_q(g,h)-V(g,h))^2+d_q\big]\,d\Pi_P
                  \le C_k \begin{cases}
                      d & \text{全受控},\\
                      W\sqrt d & \text{一根弱腿}.
                            \end{cases}                              \tag{3}
  $$
  还可在积分里乘任意固定幂 $(1+V_q)^p$，常数换成 $C_{k,p}$。若只检验 $g=h=f$，一根弱腿的第二行还可换为 $C_{k,p}W(\delta+d)$。

(1)–(2) 亦允许受控窗带号，把总质量理解为路径积分，拆成正负部分即可。特别在三维[磁四阶绝对可和](../summable/window.md#结论)的二进尺度上，若 $\liminf Rg_R>0$，则固定盒中任意固定条普通磁窗桥的指定配对误差绝对可和，(3) 第一行的非负量也可和。确实仅须用一枚固定光滑非负大窗覆盖全部磁端后作方差归一，真实方差有正上下界。这里的可和性针对 $\|\Pi_P\|-\prod_P V$ 以及余图磁二点的**均方**误差，未对路径律作总变差可和的声称。

## 一根弱腿的两场亲和度

写 $d\nu=d\mu_{wf}/W$，$M_q(t)=\langle e^{tX_f}\rangle_q$，$P(t)=M_{\mathbf1}(t)$，$R_t=M_q(t)/P(t)$，$m_w(t)=\langle X_w\rangle_{tf}$。则对实 $a\ne b$，
$$
     \int\sqrt{R_aR_b}\,d\nu
                        \ \ge\ \frac{m_w(a)-m_w(b)}{W(a-b)} .
                                                                    \tag{4}
$$
这是[同窗亲和度 (1)](../plateau/affinity.md#两个实场)的端点极化。具体在该页 (4) 的两份匹配里，第一处微分都改用 $w$ 方向，平移仍用 $af,bf$。故起槽给 $Cw$，末槽作差仍为 $\pm(a-b)Cf$，边权不变。因 $w,f$ 非负，逐路用同一收缩界及等距性。该页 (5) 后的变分上界与剩余槽传递得到 $w,f$ 路径权，除以 $W$ 就是 (4)。所选双线性型只需让两份未微分的张量取等，与微分方向无关。

平面转动或按一根场腿的接法有 $\int R_t d\nu=m_w(t)/(tW)$，$t=0$ 连续取值。由[单弱方向的交错](../traceaxis/tilt.md#与普通源相同的交错)，写 $u=t^2/2$，
$$
  \frac{m_w(t)}{tW}
        =\int\frac{d\pi(x)}{1+ux},\qquad
                \pi([0,\sqrt d])=1,\qquad \int x\,d\pi(x)=\delta .
$$
在 $u=0$ 比较一次项即得末式。取 $b=0$，得到
$$
         \boxed{\qquad
          \int(\sqrt{R_t}-1)^2 d\nu
                  \le 1-\frac{m_w(t)}{tW}\le t^2\delta/2 .
              \qquad}                                               \tag{5}
$$
也有带场行比较。令 $K_{ab}(H)=\langle Y_a Y_b\rangle_H$，$Y=\sqrt2\,s^2$，$H$ 作用于第一色。则任意实窗 $g$ 有
$$
  \int R_t\,\big(K^q_{fg}(tf)-K_{fg}(tf)\big)^2d\nu
             \ \le\ -\frac2{W t^3}\left.\frac{d}{du}
                                  K_{wg}(tf+ug)\right|_{u=0}
                         \qquad(t>0).
$$
确实将 (4) 两份场同时加 $ug$，原差方向仍为 $2tf$。对 $H_\pm=ug\pm tf$ 用 $m_w(H)=K_{wH}(H)$，两份质量之和减去亲和度的两倍至多 $-u(K_{wg}(H_+)-K_{wg}(H_-))/(tW)$。除以 $u^2$ 取限，左边为 $\int R_t(m_g^q(tf)-m_g(tf))^2d\nu$，再用 Ward 等式即得。同窗的行公式见[反向实场 (1)](../plateau/current.md#带场的二次型界)。

## 压住方差尾及余图亏损

对任意固定 $p\ge0$，
$$
       \int (1+V_q)^p\big[(V_q-1)^2+d_q\big]\,d\nu
                                         \le C_p(\delta+d).
                                                                    \tag{6}
$$
固定 $s=1/16$，在 $u=s,2s$ 用 (5) 和 $0\le u-\log P(\sqrt{2u})\le u^2d/2$，得
$$
        \int\big|\sqrt{M_q(\sqrt{2u})}-e^{u/2}\big|^2\,d\nu
                                           \le C(\delta+d^2).
$$
同[同窗方差 (6)](../plateau/affinity.md#同窗方差的线性界)的逐图两剂量比较给 $\int(V_q-1)^2d\nu\le C(\delta+d^2)$。还可令此项乘 $(1+V_q)^p$。因为固定任意整数 $m\ge p+2$，有 $M_q(\sqrt{2s})\ge (2s)^m V_q^m/(2m)!$，由一项偶矩及 Jensen。故 $V_q$ 大于只依赖 $p$ 的常数时同一个平方差就可支付整个尾部。这也支付 $d_q\le V_q^2$ 的加权大值尾。

对剩余图只需未加幂的 $d_q$ 积分。实际配对给
$$
           \int V_q\,d\nu=1-\delta,\qquad
           \int\frac{\langle X_f^4\rangle_q}3\,d\nu
                           =\frac{\langle X_w X_f^5\rangle}{15W}.
$$
末项是 $P(\sqrt{2u})m_w(\sqrt{2u})/(\sqrt{2u}\,W)$ 的二次导数在零的值，故为 $1-d-2\delta+2\int x^2d\pi(x)$。从而
$$
            \int d_q\,d\nu
                      \le d+\int(V_q-1)^2 d\nu .
$$
合并即得 (6)。在 $w=f$ 时 $\delta=d$。

## 逐条从一根桥传到任意表

先全部其它端都取 $f$，首桥 $w,f$。由 (6) 归纳，对任意固定 $k,p$，
$$
       \frac1W\int(1+V_q)^p[(V_q-1)^2+d_q]\,d\Pi_P
                                          \le C_{k,p}(\delta+d).
                                                                    \tag{7}
$$
具体给定已读的余图 $q$，在其上再读 $f,f$，新余图记为 $q'$。若 $V_q=0$ 则新增桥无质量。否则将 $f$ 除以 $\sqrt{V_q}$，对这一步用同窗 (6)，并乘回质量 $V_q$，得
$$
 \int (1+V_{q'})^p[(V_{q'}-V_q)^2+d_{q'}]\,d\mu^q_{ff}
                               \le C_p(1+V_q)^p V_q d_q .
$$
还需 $\int(1+V_{q'})^p d\mu^q_{ff}\le C_p V_q(1+V_q)^p$。这由同窗配对和磁偶矩界给出，对整数 $m$，$V_{q'}^m\le\langle X_f^{2m}\rangle_{q'}$，加回一条同窗桥只多两枚同窗腿。再把 $(V_{q'}-1)^2$ 按 $V_q$ 拆成两项，按此前桥表的 (7) 取稍大的 $p$ 即证归纳。

一般 $P$ 可由同窗表支配。为取得 (3) 的二点误差，取 $f\le l\le3f$ 作新大窗，按自身方差规范后应用 (7)。由[受控子窗](../spur/mixed.md#受控子窗)，$d(l)\le 3^4 d$，这里先指未归一亏损；$1\le V(l,l)\le9$，$W\le V(w,l)\le3W$。若原端全受控，可全部改为 $l$，从而取 $\delta_l=d_l$；若保留一根弱腿，只需 $\delta_l\le\sqrt{d_l}$。取 $l=f,f+g,f+h,f+g+h$ 作二次差，再将有号窗拆正负。$V_q(f,f)\le V_q(l,l)$，也给带权版本。

## 指定配对的误差

先全受控，按 $k$ 归纳，$k=1$ 恒等。读掉第一条 $(a,b)$，在余图对剩余 $k-1$ 条用 (1) 的归纳式，按 $f$ 的余图方差乘回，误差为
$$
                          C_k V_q^{k-3}d_q
$$
在 $k\ge3$ 时使用；$k=2$ 余下一条无需误差。$V_q=0$ 时其余桥全无质量，相应差取零。对第一条积分由 (3) 上控。于是只剩
$$
      \int \prod_{\ell=2}^k V_q(a_\ell,b_\ell)\,d\mu_{ab}
                      -V(a,b)\prod_{\ell=2}^k V(a_\ell,b_\ell).
$$
把各因子绕原值展开，至少两项误差的部分由 $|V_q(a_\ell,b_\ell)|\le V_q$ 和带权 (3) 取两项 Cauchy 得 $O_k(d)$。恰好一项误差的积分由四腿的[受控磁窗极化](../spur/mixed.md#同号两腿的双线性型)给 $O(d)$。确实
$$
     \int V_q(c,e)\,d\mu_{ab}=\langle X_a X_b Y_cY_e\rangle ,
$$
而三种配对的二点积差可由三个同号对的四腿差线性解出。其余因子都为原图受控二点，完成 (1)。

若有一根弱腿，先读该桥 $\mu_{wb}$，其余全受控，用已经证明的 (1)。带权 (3) 给含 $d_q$ 项及至少两项误差的 $O_k(W\sqrt d)$ 界。对单项误差用[任意弱端的两探针](../spur/mixed.md#同号两腿的双线性型)，允许 $b\le f$。具体将该页的三个四腿差写成 $R_{wc;be},R_{we;bc},R_{wb;ce}$，每个均为 $O(W\sqrt d)$，由对两个非负受控窗极化并使用 $|R_{w a;v v}|^2\le R_{ww;vv}R_{aa;vv}$，$a,v\le f$。即得 (2)。
