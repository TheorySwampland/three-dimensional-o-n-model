# 首次离开前的单臂时间下尾

**研究推导，待复核。** 取[单臂占据](occupation.md)的三维 $\beta_\chi$ 自由 XY、普通桥 $\mu_{xy}$、联合纪录 $\mathcal E$ 和 $\Gamma_s=s^3 b_s$。记 $D=|x-y|_\infty$，$\tau_R$ 为从 $x$ 首次到达 $x+\partial Q_R$ 的步号，$T^{<}$ 为在此步号前的总时间，不计该次到达的停留。对整数 $1\le s\le R\le D$，令
$$
       m(s,R)=\#\{j\in\mathcal E:s\le 2^j\le R\},\qquad
       B_s=\max_{2^j\le s}(2^j/s)^\rho b_{2^j}.
$$
则有
$$
        \boxed{\quad
          \mu_{xy}\{T^{<}\le s^3 B_s\}
                    \le C a_D \exp[-c m(s,R)] .
         \quad}                                                     \tag{1}
$$
可以换成首达以前访问过的不同点数或步数。相比[全格距极限下的首达](../amplitude/first.md)，这里在没有极限假设时按纪录数计费，且允许任意 $D/R$。

只须 $m=m(s,R)$ 足够大。取其中最小的 $\lfloor m/2\rfloor$ 个纪录，半径集为 $\mathcal S$，每个 $t\in\mathcal S$ 均有 $t/R\le 2^{-m/2+1}$。用 $T^{>}(I_t)$ 表示首达以后在 $I_t=(x+Q_t)\setminus(x+Q_{\lfloor t/2\rfloor})$ 中的全部时间。先证
$$
        \int T^{>}(I_t)\,d\mu_{xy}
                     \lesssim a_D\,\Gamma_t(t/R)^{1/2}.             \tag{2}
$$

对 $i\in I_t$ 将首达后的 $T_i$ 作时间切口。按[双臂迟返 (6)](../axis/palm.md#一条臂的迟返)的证明，这份未归一质量至多为 $C a_D\sqrt{B_t B_R}$。说明这里 $D$ 不必是纪录。切开后两条指定桥自 $i$ 出发，第一条终点 $x$，曾走出 $i+Q_{\lfloor R/2\rfloor-1}$。在第一条走到 $i+\partial Q_{\lfloor |i-x|/4\rfloor}$ 时截取传递权，保留该局部削弱，然后对续路用[推远镜面与两个平方](../amplitude/first.md#前缀上的两个平方)。小 $t$ 时可用空前缀。按距离 $d$ 从 $R/2$ 的固定倍数起以比至少 $3/2$ 递增，每档只有固定个镜像点 $w$，$|w-i|\asymp d$，且可取 $|w-y|\gtrsim d\vee D$。
每项 $J_w$ 满足
$$
     J_w^2\le H_{wy}(i)[J_w+C B_t G(w-y)],\qquad
     H_{wy}(i)\lesssim a_{d\vee D} B_{d\wedge D}.
$$
根闭迹付 $B_t$，第二式是[单远端 (2)](occupation.md#本地数据)。由 $a_l/a_n,\ B_l/B_n\lesssim n/l$ 对 $l\ge n$ 成立，得
$$
              J_w\lesssim a_{d\vee D}\sqrt{B_t B_{d\wedge D}}.
$$
按 $d\le D$ 和 $d>D$ 两边求几何和，不需要除以 $G(x-y)$，故只用 $a_D$ 即得所称上界。对 $i$ 求和，用 $B_t\asymp b_t$ 和 $B_R/B_t\lesssim t/R$ 得 (2)。

于是迟返总量 $\sum_{t\in\mathcal S}T^{>}(I_t)/\Gamma_t$ 超过一的质量至多 $C a_D e^{-c m}$。若 $T^{<}\le s^3 B_s$，则首达前对相同和式的贡献至多为常数，因为各环带不交且 $\Gamma_t\gtrsim s^3 B_s$，后式由 $\rho<3$。未记录的该次到达不在所考察环带。因此由[单臂占据 (1)](occupation.md)即证 (1)。由于每处总时间至多一，它也控制不同点数的下尾。

## 真实的幂下尾

在 $\mathcal E$ 中可保留正下密度的 $\mathcal E'$，使 $R=2^j,\ j\in\mathcal E'$ 时对一切 $s\le R$ 有 $m(s,R)\ge c_0\log(R/s)-C$，见[后缀筛选](../axis/contact.md#纪录之间的距离)。对这些 $R$ 和 $1/\Gamma_R\le u\le1$，有
$$
       \mu_{xy}\{T^{<}\le u\Gamma_R\}\lesssim u^\eta a_D
$$
对某个固定 $\eta>0$ 成立。确实，取 $s=\lceil R u^{1/3}\rceil$，由轴值递减 $B_s\ge b_R$，故 $s^3 B_s\ge u\Gamma_R$，且 $R u^{1/3}\ge1$。对不同点数或步数，可允许所有 $0<u\le1$。
