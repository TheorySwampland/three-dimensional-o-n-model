# 软端阈值的指数移动与跨荷窗的对数增益

在一个有限连通自由截面 $B$（至少两个点）上取零场铁磁 XY，层内作用每端各计一半，时间边同为 $\beta>0$。取[原格点转移核](../lee/spectrum.md) $K$ 和归一化 $P=K/\lambda_0$。记截面点数 $M=|B|$，荷 $q$ 首态相对真空能量 $E_q$，并置
$$
 m=E_1,\qquad \delta=\min(1,\Delta_{0,+}),\qquad
 \gamma_q=E_{q+1}+E_{q-1}-2E_q.
$$
$\Delta_{0,+}$ 是荷零角反射偶空间内首个与真空正交的态相对真空的能量。若该空间只有真空取无穷。下面把**一个小荷处偏离二次谱**与**另一个大荷处能量太低**这两件事放到一起。

## 结论

存在绝对常数 $C_0,k_0$，使任一整数 $k\ge k_0$ 且 $km\le1$ 时，以下两种结论至少有一条成立。

* 在同一截面，所有 $q\in\mathbb Z$ 满足
$$
 0\le 2m-\gamma_q\le C_0 m q^2/k^2,\qquad
 0\le m q^2-E_q\le C_0 m q^2(q^2-1)/k^2 .                              \tag{1}
$$
* 在同一截面，所有整数 $J\ge C_0 k$ 满足
$$
 \boxed{\qquad
 \frac{E_J}{J}\ge
 \frac{c\,\delta}{k[1+\log_+(\beta M/\sqrt k)]}
                  \log(J/k) .
 \qquad}                                                             \tag{2}
$$

特别地，给定 $A\ge1$，若对固定 $Q>2A$ 有 $E_Q\le A m Q$，则对充分小的 $m$ 及**所有** $J\ge C_{A,Q}$ 有
$$
            \frac{E_J}{J}\ge
            \frac{c_{A,Q}\delta\log J}{1+\log_+(\beta M)} .             \tag{3}
$$
取只依赖 $A,Q$ 的固定大 $k$ 即可排除 (1)。[首投影压低](residuegap.md)只读固定荷时，结合 $\max_x|\langle\psi_1,z_x\psi_0\rangle|^2\ge1/M$ 得到 $\delta\lesssim m\log(2M)$。若 $E_J/J\lesssim m$ 一直延伸到 $J$，(3) 把这个中性隙上界除以 $\log J$。这个增益在同一有限自由截面取得。

在题设临界温度，若 $T=\mathcal T_R$ 是足够大的刚度纪录且 $Rm\ge b>0$，则由[纪录谱窗 (1)](../lee/spectrum.md)取 $J\asymp T$，$E_j\le C j/R$ 直至 $J$。固定 $A\ge C/b$、$Q>2A$，(3) 给出
$$
 \boxed{\qquad
 R\Delta_{0,+}\le C_b\,\frac{\log(2R)}{\log(2+T)} .
 \qquad}                                                             \tag{4}
$$
截断到 $\delta\le1$ 在此可去掉，因为右端为 $o(R)$。尤其在 $T\ge R^\alpha$、$\alpha>0$ 固定的纪录上，$R\Delta_{0,+}$ 必须有界，无需全格二点测度的非接触条件。
另一方面若在题设 $\beta_\chi$ 处 $\liminf Rm>0$ 且 $\liminf R\delta/\log(2R)>0$，则对任意充分大的固定正整数 $q$ 有
$$
 \liminf_{R\to\infty} R E_q(R)/q\ge c\sqrt{\log q}.
$$
先对这一固定荷选 $k=\lceil\sqrt{\log q}\rceil$，再令 $R$ 增大。$km\le1$ 在充分大 $R$ 成立，因为 [无质量性](lowband.md) 给出 $m\to0$。若 (1) 成立，在 $j=\lfloor c_1 k\rfloor$ 取充分小的固定 $c_1$ 得 $E_j\ge m j^2/2$，用整数凸性有 $E_q/q\ge E_j/j\ge c m k$。另一情形直接在 (2) 取 $J=q$，有 $R E_q/q\ge c\log(q/k)/k$。二者都给所称的增长。本段的两个临界附加条件尚未证明。

## 两端均加可调的实场

先在固定截面作时间自由穷竭。对两层相距 $n\ge1$ 的整层场，强度均为 $h$，相对角为 $\varphi$，记零角曲率为 $t_n(h)$。设 $\psi_0$ 是正单位真空向量，$X$ 是层内各点余弦之和，置
$$
 v_h=\frac{e^{hX}\psi_0}{\langle\psi_0,e^{hX}\psi_0\rangle},
 \qquad
 b_j(n;h)=\langle \Pi_j v_h,P^n\Pi_j v_h\rangle ,
$$
$\Pi_j$ 是整个荷 $j$ 空间的投影。$\sum_j b_j(n;h)e^{\mathrm i j\varphi}$ 正是两端角配分除以两个单端配分并乘回真空配分。这可先在有限柱上把时间两端移远，用真空首投影得到。下文固定 $h$ 时简写 $b_j(n)$。有
$$
 b_0(n)\ge1,\quad
 \sum_j b_j(n)\le\exp(2\log(2)t_n(h)),\quad
 b_1(n)/b_0(n)\ge t_n(h)/(2+t_n(h)).
                                                                         \tag{5}
$$
后两式是[混合压强与两标签角比 (1)–(2)](../lee/phase/angle.md)。同一角分解说明归一化的荷系数是独立 Bernoulli 和平移后的极限，且关于零对称。于是当 $t_n(h)\ge k$ 时，按[固定比例范围的鞍点比较](terminal.md)有
$$
             b_j(n)/b_0(n)\ge e^{-C k}\quad (|j|\le k).
                                                                         \tag{6}
$$
这里只用鞍点估计的粗界。也可由所引证明在 $|j|\le c k$ 内取倾斜参数 $O(|j|/t_n(h))$，中心质量比有正常数下界，即足下文使用。

由[相位单调性](../lee/phase/rayleigh.md)和[横向核随场下降](../lee/response.md)，$t_n(h)$ 随 $h$ 不减且
$$
          t_n(h/2)\ge \tfrac14 t_n(h),\qquad t_n(h)\le h^2 M^2 .         \tag{7}
$$
事实上 $t_n(h)$ 是 $h^2$ 乘两整层间横向核之和。以上有限图比较均可先读有限个场和有限个角，再用有限截面真空穷竭。场强连续性由有界层函数直接得到。

## 一次长度移动

取 $s=\lceil C_1 k/\delta\rceil$，其中 $C_1$ 是充分大的绝对常数。关键断言为
$$
 \boxed{\quad n\ge s+1,\quad t_n(h)\ge k,\quad t_{n-s}(h)\le4 k
             \quad\Longrightarrow\quad\text{式 (1) 成立} .\quad}       \tag{8}
$$
这是对同一场强的两次读取。特别地，$s$ 不含任何横截面点数。

以 $\psi_j$ 表示荷 $j$ 的单位首向量，写
$$
 b_j(a)=w_j e^{-aE_j}+r_j(a),\qquad
 w_j=|\langle\psi_j,v_h\rangle|^2,\qquad w_0=1 .
$$
由[中性偶谱比较 (2)](distinct.md)，所有荷的所有非首态能量均至少为 $\delta/2$。因此若 (8) 左端成立，应用 (5) 在长度 $n-s$ 的上界有
$$
        0\le r_j(a)\le
          e^{-s\delta/2}\sum_i b_i(n-s)
          \le e^{-C_1 k/2+8\log(2)k}
                          \qquad (a\ge n).
$$
取整数 $l=\lceil1/(km)\rceil$，则 $1/k\le lm\le2/k$。按[整数凸性与曲率上界](quadratic.md)，$E_j\le m j^2$。于是由 (6)，先取 $C_1$ 充分大，再取 $k_0$ 充分大，对 $a=n,n+l$ 和 $|j|\le c k$，都有
$$
             \log b_j(a)=\log w_j-aE_j+O(k^{-5}).                      \tag{9}
$$
具体说，在 $n$ 处的首项至少为 $e^{-C k}/2$，再走 $l$ 步衰减因子至少为 $e^{-2k}$，均可吸收上述余项。

令 $d_j(a)=2\log b_j(a)-\log b_{j-1}(a)-\log b_{j+1}(a)$。按 (5) 有 $d_0(n)\le4/k$。按 (9)，$d_0(n+l)=d_0(n)+2lm+O(k^{-5})\le C/k$。因此两个长度都可用[负实根系数平坦性 (3)](quadratic.md)，结合对称性得
$$
                 |d_j(a)-d_0(a)|\le C j^2/k^3 \quad (|j|\le c' k).
$$
对两个长度相减再用 (9)，所有 $\log w_j$ 消去。除以 $l$ 后得到
$|\gamma_j-2m|\le C m j^2/k^2$。范围外用 $0\le\gamma_j\le2m$。从 $E_0=0,E_1=m$ 起累加得到 (1)。这证明 (8)。

## 反复减半

若 (1) 不成立，则 (8) 的逆否命题和 (7) 给出
$$
    n\ge s+1,\quad t_n(h)\ge k
       \quad\Longrightarrow\quad t_{n-s}(h/2)> k .
$$
这一步对新的较小场也成立。迭代 $a=\lfloor(n-1)/s\rfloor$ 次得到 $k\le t_{n-as}(2^{-a}h)\le4^{-a}h^2 M^2$。故
$$
 \boxed{\qquad
 t_n(h)\ge k\quad\Longrightarrow\quad
 n\le C\frac{k}{\delta}\,[1+\log_+(hM/\sqrt k)] .
 \qquad}                                                            \tag{10}
$$
全过程没有使用曲率关于长度的单调性。等价地，只要 (1) 失败，产生固定曲率 $k$ 所需的软场阈值在每增加 $s$ 层后至少翻一倍。

令 $T_N$ 表示同一自由截面上相隔 $N$ 的两层各自固定为统一角的曲率。取 $h=\beta$，由相位单调性
$$
                        t_n(\beta)\ge T_{n+2}.
$$
确实，切去两个受场层外的所有时间边，保留两层之间的普通边。此时每个场项正好是一条通到相应固定端的原时间边。两固定面内部边贡献角度无关的常数。因而 (10) 表明，在某个整数
$$
           N\ge3,\qquad N\le C(k/\delta)[1+\log_+(\beta M/\sqrt k)]
$$
处有 $T_N<k$。例如可取比 (10) 右端大一的整数作 $n$，再令 $N=n+2$。

## 由固定荷延伸到增长荷

记 $c_j$ 是上述硬端长度 $N$ 的角配分 Fourier 系数。由[中间接线串接 (7)](quadratic.md)，
$$
                      c_j/c_0\ge e^{-N E_j}.
$$
另一方面 $c_0/\sum_j c_j\ge c/\sqrt{1+k}$。这是因为 $c_j\le c_0$，归一化后方差为 $T_N<k$，用 Chebyshev 即得。在[两标签角分解](../lee/phase/angle.md)的各因子中用 $\log(1+p(\cosh v-1))\le p(\cosh v-1)$ 再求和，得到对任意 $v\ge0$，
$$
         vJ-NE_J
         \le \log\!\left(\sum_j c_j e^{vj}/c_0\right)
         \le k(\cosh v-1)+\log(C\sqrt{1+k}).
$$
对 $J\ge C_0 k$ 取 $v=\log(J/k)$，即得 $N E_J\ge cJ\log(J/k)$，从而得到 (2)。至此固定截面的二择一已经证明。

## 临界应用与极限次序

(4) 中的临界应用只用纪录选取和该列的近线性窗。若 $Rm$ 允许变小，在同一纪录上也可先取任意满足 $k_0\le k\le J/C_0$ 且 $km\le1$ 的整数 $k$。此时或由 (1) 及荷凸性有 $Rm\le C/k$，或由 (2) 有
$$
              R\delta\le C k\log(2R)/\log(J/k).
$$
第一种情形只需把 (1) 用于 $\lfloor c k\rfloor$，其中 $c$ 固定充分小，再用纪录窗的线性上界。没有得到从 $\beta_\chi$ 排除这两种情形的估计。以上每个有限截面的能量都先固定截面及整数荷，以时间方向的无限长定义。读取硬端配分时仍是同一有限截面，从未将横向边界换作周期边界。
