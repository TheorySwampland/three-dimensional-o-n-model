# 以任意一枚完整内点起步的单侧时间下尾

**原格推导，待复核。** 假设与[逐点时间](visit.md)相同。给定任意一枚弱外根 $w$，从 $0$ 到 $w$ 的普通复桥记为 $\Pi$，质量 $A_0>0$。不平均起点。$T^<$ 只计首次到达 $\partial Q_s$ 以前的实际时间，$T^>$ 计此次停留结束以后的实际时间。记
$$
         M=M_1(s),\qquad M_*=\max_{1\le l\le s} M_1(l).
$$
固定 $0<\rho<1/16$，$L,R_0$ 为固定充分大的整数。令 $R_j=\lfloor s/L^j\rfloor$，对各个 $j\ge1$、$R_j\ge R_0$ 预先取
$$
         I_j\subset Q_{R_j}\setminus Q_{\lfloor R_j/2\rfloor},
                 \qquad |I_j|\ge \rho R_j^3 .
$$
例如可取各档中正第一轴方向的一个小格盒。$B(h)$ 为 $R_j\ge h$ 的这些 $I_j$ 的并，$1\le h\le s$。

## 全程和首达前

有固定 $c>0$，对任意 $\epsilon>0$ 及 $0<u\le1$，
$$
 \boxed{\qquad
     \Pi\{T_{B(h)}\le u\Gamma_s\}
         \le C_{\epsilon} M^\epsilon
                      [u^c+(h/s)^c] A_0.
       \qquad}                                                      \tag{1}
$$
对首次到达以前的读数，存在固定 $c'>0$ 使
$$
 \boxed{\qquad
     \Pi\{T_{B(h)}^<\le u\Gamma_s\}
         \le C M_*^{\,2}
                      [u^{c'}+(h/s)^{c'}] A_0 .
       \qquad}                                                      \tag{2}
$$
由总质量截断，(2) 也可写成 $C_\epsilon M_*^\epsilon[u^{c_\epsilon}+(h/s)^{c_\epsilon}]A_0$，但此时指数依赖 $\epsilon$。两式都允许将时间换成相应路段在 $B(h)$ 中访问的不同格点数，因为每点全部时间至多一。取 $w$ 为非负端权时逐端相加。

### 完整点的初期误差

令 $f_r$ 为 $Q_r$ 上均匀概率。取任意固定 $\zeta>0$。由[一阶格差及单点下界](regular.md#单点和差分)，对 $r\le s$，
$$
                |G(f_r,w)-A_0|
                   \le C_\zeta M^\zeta (r/s) A_0 .                 \tag{3}
$$
取 $n=\lceil\log_L(C'_\zeta M^\zeta)\rceil\vee0$，$C'_\zeta$ 足够大。将 $j>n$ 的档重新从一编号，起始长度换成 $s'=s/L^n$，半径恰为 $\lfloor s'L^{-j}\rfloor$。若还有 $k$ 个连续可用档，对这 $k$ 档有
$$
    \int\exp\!\left(-\lambda
           \sum_{j=n+1}^{n+k} T_{I_j}/\Gamma_{R_j}\right)d\Pi
                                      \le \theta^k A_0              \tag{4}
$$
其中 $\lambda>0$，$0<\theta<1$ 与 $\zeta$ 无关。

确实使用[指定根的相对递推 (7)–(10)](../arm/fixed.md#各级质量的相对递推)和[方向集合](../arm/cone.md#每档可指定一个方向)。需要替换的初始输入是该文的 (7)。其中 $S_1=A_0$，$P_{1j}=G(f_{R_{n+j}},w)$，由 (3) 得 $|P_{1j}-S_1|\le L^{-j} A_0$。该文的检查量 $U_j$ 按[任意弱端的初始误差 (4)](../arm/weakcone.md#平均后比较初期的响应)中逐起点的部分，有
$$
          U_j(q_1)\le C(R_{n+j}/s)^\eta G(f_{R_{n+j}},w)
                           \le C' L^{-\eta j} A_0 .
$$
原证明中卷积平均只为比较初期的普通二点，这里已有 (3)。减小递推指数并固定充分大的 $L$，得到需要的 (7)。其后各步只读当前表，含 $w$ 的因子均为该表的真实响应。故 (4) 成立。没有对被删弱后的图再用 (3)。

置 $v=\max(u,h/s)$，保留原先从第一档起满足 $R_j\ge\max(R_0,h,su^{1/6})$ 的档数 $J$。有 $J\ge c_1\log(1/v)-C$，其中 $c_1$ 固定。对 (1) 中的事件，按 $b_r$ 单调有
$$
          \sum_{j=1}^J T_{I_j}/\Gamma_{R_j}
                           \le u(s/R_J)^3\le1
$$
在 $J>0$ 时成立。用 (4) 或总质量，上界为 $C\theta^{J-n} A_0$，即 $C_\zeta M^{\zeta|\log\theta|/\log L} v^c A_0$。取小的 $\zeta$ 得 (1)。特别若 $K\ge M^\delta$、$\delta>0$ 固定，$u,h/s$ 都至多为 $K$ 的某个固定负幂，则 (1) 的右边仍有 $K$ 的严格幂降。

### 一枚固定端的迟返

对 $1\le r\le c_0s$ 有
$$
       \int T^>_{Q_r}\,d\Pi
             \le C_\epsilon M_* M^\epsilon
                        A_0 \Gamma_r\sqrt{b_s/b_r}.                \tag{5}
$$
使用[任意弱端的晚到切口 (2)–(3)](../arm/weaktail.md#在余图中改接一枚硬端)，固定 $x=0$，$i\in Q_r$，$l=1\vee |i|_\infty$。在小盒内的一条短前缀结束以后，所有用于覆盖 $i+\partial Q_{\lfloor s/3\rfloor}$ 的半径 $\lfloor s/1000\rfloor$ 小盒及其四倍邻域仍完整。故该文唯一引入对数的换端处可直接用 $M_*$，测试窗为这些小盒的三倍。令
$$
          F_i=\operatorname{unif}(Q_s)
                       \mathbf1_{\{|j-i|_\infty\ge s/4\}}
$$
表示均匀概率在该区域的限制，不重归一。所有三倍窗均可用 $C F_i$ 上盖。对该文的 $B_{xi}$ 应用原来的双份 Ginibre 比较，得到
$$
 \begin{split}
           \int T_i^>\,d\Pi&\le C M_* B_{0i},\\
           B_{0i}^2
                &\le C(2i-F_i-w)
                      [B_{0i}+C b_l G(F_i,w)] .
 \end{split}
$$
第二行中 $C(2i-F_i-w)$ 表对 $F_i$ 的一枚标签求和。保留其远离 $i$ 的限制，由[分离标记 (1)](visit.md#分离的标记与普通端)至多为 $C_\epsilon b_s M^\epsilon a(s)$。又 $G(F_i,w)\le a(s)\lesssim A_0$，故逐点有
$$
               \int T_i^>\,d\Pi
                    \le C_\epsilon M_* M^\epsilon A_0\sqrt{b_s b_l}.
$$
按二进壳求和即得 (5)。

取 $v=\max(u,h/s)$ 足够小，$r=\lfloor s v^{1/6}\rfloor$。此时 $r\asymp s v^{1/6}$，因 $v\ge1/s$。对某个固定 $0<\eta<1/4$，有
$$
             u\Gamma_s/\Gamma_r\le C v^{1/2},\qquad
                     \sqrt{b_s/b_r}\lesssim v^{2\eta}.
$$
由 (5)，晚返在 $Q_r$ 中的时间超过 $v^\eta\Gamma_r$ 至多付 $C M_*^2 v^\eta A_0$。在余下的首达短时间事件中，半径处于 $[h,r]$ 的档合计全程时间至多 $C v^\eta\Gamma_r$。对其中满足 $R_j\ge r v^{\eta/6}$ 的档应用 (4)，从超过 $n$ 的第一个符合档开始即可。若略过更多大档，初期误差只会减小。符合档数至少为 $c_2\log(1/v)-C$ 再减 $n$，指数费用有常数上界，同 (1) 的证明得到 (2)。

由[远删保护](../fractal/protect.md#先读一条普通桥)及[场路保护](../wire/field.md#完整格块的保护)，两式和 (5) 也可加入远处的非负时间剂量及非负纵场，条件同[逐点时间末节](visit.md#在远处给过时间剂量)。右边用同一张图、同一剂量下的总质量。这里的各档延伸至近端，尚不能把 $h/s$ 固定为正数，再从 (1) 或 (2) 使相对质量趋零。
