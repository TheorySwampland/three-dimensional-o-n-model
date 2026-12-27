# 真自旋薄壁的一荷乘积

研究推导，待复核。沿用[原表同壁位置平均](../enhancement/wharf.md#结论)、[两份薄面记录 (9)](surface.md#间距较小的薄片)。在给定同一表的两端角图有一荷近似时，不能对依赖整表的两只因子分别取表均值。这里先用两枚**分开的二维磁窗**替换相应因子，再按两组新的薄面分解。试读磁窗仍取三维均匀窗。

## 结论和尺度

取[同色稀释](../enhancement/net.md#尺度与结论)中的一步，用 $n$ 表该页的 $N=R/r$，$R$ 是外部格长。采用原页参数 $\varepsilon,\epsilon,h,\sigma$，$z=x+h$，$D_*\asymp r n^z$ 为母格长，$s\asymp r n^x$ 为子格长，$l\asymp s n^{\epsilon h}$，$D\asymp c D_* n^{-\sigma}$。中心 $o$ 在合格子格上取同色的均匀分布 $\pi$。以 $Z$ 记母格完整**真自旋**壁，$X_o$ 为子格稍扩后真自旋壁，半径 $\lesssim s$。小盒 $o+Q_l$ 在母格内，中心距母格壁至少固定倍 $D$。令
$$
    T_o=\frac1{\sqrt2}\left[\frac{\omega}{a_l}\sum_i f_o(i)P_i\right],
                      \qquad \omega=n^{-\epsilon h/4}.
$$
$f_o$ 是同色稀释中的试读格胞均匀概率，$[u]$ 截到模 $1/4$，$T_o$ 正是双位输出除以 $\sqrt2$ 后在给定真样本时的均值。下文取 $n$ 足够大，且对每个预定 $H$ 允许取 $R\ge n^{C_H}$。不涉及先设全格距收敛。

以 $\mu$ 表真实零场律。存在只读 $X_o$ 的向量 $b_o$、只读 $Z$ 的向量 $g_o$ 和实二维矩阵 $M_o$，满足
$$
 \boxed{\begin{gathered}
       E_\mu b_o=0,\qquad
          \|b_o\|_\infty\lesssim n^\kappa a_l/a_s,\qquad
          \sigma_{\min}(M_o)\gtrsim\omega,\qquad
          \|g_o\|_\infty\lesssim n^\kappa a_D/a_l ,\\
       \int\!\left[
          \mathsf H^2\!\left(\mu_{X_o\mid Z},
                      (1+b_o^{\mathsf T}g_o(Z))\mu_{X_o}\right)
               +|E_\mu[T_o\mid Z]-M_o g_o(Z)|^2\right]\,d\pi(o)
                       \le n^{-k(z)+k(x)-\varepsilon h/4}
       \quad\text{除去 }O_H(n^{-H})\text{ 的 }Z\text{ 概率}.
 \end{gathered}}                                                     \tag{1}
$$
$\kappa>0$ 可任意小，$\sigma/h,\epsilon$ 相对 $\varepsilon$ 足够小，如所引稀释步骤。特别 $\|b_o\|_\infty^2\|M_o^{-1}\|_{\rm op}^2=o(1)$。误差是同一份 $Z$ 上的候选位置平均。$b_o,g_o$ 不读未观测的半径或角。

## 选两枚薄窗

在 $o+Q_l$ 内取边长 $\asymp l$ 的坐标方片 $I$，距 $X_o$ 至少 $c l$。在母格外取边长 $\asymp D_*$ 的方片 $J$，离母格距离 $\asymp D_*$。定义
$$
      U_0=\frac1{a_l|I|}\sum_{i\in I}P_i,\qquad
      V_0=\frac1{a_{D_*}|J|}\sum_{j\in J}P_j .
$$
$U,V$ 分别是按同向径向截到 $L=n^\kappa$ 的 $U_0,V_0$。对所有固定 $p$，
$$
          \|U_0\|_p+\|V_0\|_p+\|a_l^{-1}\sum f_o(i)P_i\|_p
                                      \lesssim_p1 .
$$
给定表后展开 Wick，用[普通端二点无损正矩](../enhancement/factor.md#结论)及 Hölder。方片上每对变量独立求和，相对幂严格小于二，故不需要壁磁化的逐点比较。

下文 $E_a$ 为给定表后原角律期望。记 $t_*=a_{D_*}/a_l,\ t=a_D/a_l$。由内部正交性，以下矩阵是标量阵，
$$
              E_a[UV^{\mathsf T}]=\rho_a I_2,\qquad
              E_a[T_o V^{\mathsf T}]=\chi_a I_2 .
$$
存在确定的 $\rho\asymp t_*$、$\chi\asymp \omega t_*$，对任意预定 $H'>0$ 有
$$
               E_\lambda(|\rho_a-\rho|+|\chi_a-\chi|)
                                      \lesssim_{H'} n^{-H'}.        \tag{2}
$$
确实可选两项相应未截断矩的表均值，由[两点位置比较](../enhancement/interior.md#空间位置)和固定倍率下界得定标。截断按前述高矩任意幂小。未截断条件均值的方差按[重复词 (3)](../enhancement/fork.md#结论)。两对分别在内、外片各独立求一处，所有不同标号互距至少 $R^{1-\eta}$ 的部分，乘积平均相对真两项之积有误差 $O(R^{-c}n^C)$，取所引文的 $\eta>0$。其余位置组比例至多 $C R^{-2\eta} n^C$，在每一份的两位置之间仍距 $\asymp D_*$，故用条件二点高矩即可。将 $R\ge n^{C_{H'}}$ 的起点选大得 (2)。本页的 $\chi$ 只表上述试读交矩。


## 在每张表上重写主项

对好表，先只看活动角的内部盒 $C=o+Q_l$ 和外端 $Z$。分组使用[同壁一荷 (1)](../enhancement/wharf.md#结论)并投到母格壁，得到向量 $H(C),v(Z)$，$\|H\|_\infty\lesssim t,\ \|v\|_\infty\le1$。把原式的二吸入 $H$。写
$$
    e_o(Z)^2=
         \mathsf H^2\!\left(p^a_{C\mid Z},
                  (1+H^{\mathsf T}v(Z))p_C^a\right),
         \qquad \bar e_o^2=E_a e_o(Z)^2 .
$$
这里只在活动角上计算，固定半径后的壁记录可连同被动方向一起给出。按[同色分组](../enhancement/net.md#主项用磁窗误差才给整壁)，
$$
          \left\|\int e_o(Z)^2\,d\pi(o)\right\|_{L^p(p_Z^a)}
                           \lesssim_p (b_D/b_l)^2 g_l/g_D .         \tag{3}
$$
具体地，每组位于一座尺度 $D$ 的小盒内，二倍盒仍留在母格内。补全同色子格至各组中规则网格，总数至多固定倍。网格间距 $\lesssim l$，故各组用该文位置条件，再均匀平均。只要求固定有限阶 $p$。

定义
$$
       g^a(Z)=E_a[U\mid Z],\qquad B^a(C)=E_a[V\mid C],\qquad
                  B_X^a(X_o)=E_a[V\mid X_o].
$$
均只读活动投影及给定表。由纯首荷测试、[模板谐波界](../../../ising-to-o-n/work/xy-cft/report/wire.md#正交固定只计二荷)和[一荷接线](../enhancement/shoal.md#结论)，
$$
        \|g^a\|_\infty\lesssim L t,\quad
        \|B^a\|_\infty\lesssim L t_*,\quad
        \|B_X^a\|_\infty\lesssim L a_{D_*}/a_s .
                                                                    \tag{4}
$$
例如给定内端全部模板及共同角后，外端的有界纯一荷可用内端与外端两锁角的 $\tau_1$ 乘其模上界，因给定两组模板的联合第一个谐波模至多为 $\tau_1$。外端不在正中的情形只须将较近壳接线。试读只涉及活动角，本段所用的单位向量均按实坐标内积读取。

令 $A=E_a[U H^{\mathsf T}],\ B=E_a[V v^{\mathsf T}]$，则
$$
 \begin{aligned}
   |g^a(Z)-A v(Z)|&\lesssim L e_o(Z),\\
   \|B^a-B H\|_{L^2(p_C^a)}&\lesssim L\bar e_o,\\
   \|\rho I_2-A B^{\mathsf T}\|_{\rm op}
                       &\lesssim L^2\bar e_o+|\rho_a-\rho| .
 \end{aligned}                                                      \tag{5}
$$
首行因给定 $Z$ 后的变差受 Hellinger 控制，$U$ 均值为零。第二行先把 $V$ 换成给定 $Z$ 的均值，由给定壁后的内外独立即可，再将联合平方 Hellinger 反向按 $C$ 条件计算。两份近似的边缘均未变，因 $E_a H=E_a v=0$ 来自一荷性。末行由第二行。$A,B$ 可按原构造取为标量阵，因共同的内部旋转和反射下均为通常极向量，也可选择互相共轭的首荷表述使其内积及变换律如此。

因 $t/t_*\lesssim n^{C\sigma}$，由 (4)–(5)，把 $H^{\mathsf T}v(Z)$ 换作 $\rho^{-1}(B^a)^{\mathsf T}g^a(Z)$ 的 $L^2(p_C^a)$ 代价至多
$$
      C n^{C(\kappa+\sigma)}
                 \big(e_o(Z)+\bar e_o+|\rho_a-\rho|\big).
                                                                    \tag{6}
$$
确实先换 $B^a$，再换 $g^a$，其中 $B H$ 至多 $C Lt$。最后一项由 $B^{\mathsf T}A=A B^{\mathsf T}$ 及末行估计。两份主密度都在 $[1/2,3/2]$ 内，$\kappa,\sigma$ 相对 $h$ 充分小即可。故 (6) 同样是条件 Hellinger 的代价。再投影到 $X_o$，主项只把 $B^a$ 改为 $B_X^a$。对试读的条件均值，误差仍由同一个 Hellinger 支付，主项变成 $(\chi_a/\rho)g^a(Z)$，因 $E_a T_o=0$。

被动角从 $Z$ 向 $X_o$ 的传递可直接忽略到任意幂。具体地，给定表后，取内外正距之间的厚层，中间删被动键，外部全角钉扎在任意方向时配分增量由全正外界上盖，见[被动配分及有向比较 (2)、(4)](../passage/belt.md#对全部外部半径的一致比较)。坏层可按真实表均值指数小舍去，故两端被动联合律和自身边缘积的变差均值指数小。给定 $Z$ 的被动记录后同样按变差的均值计算。被动和活动角在给定表后独立，故上述投影误差允许改用含实际半径及两块方向的 $X_o,Z$。


## 先在一份联合律中比较，再去掉共同的表

选全局好表事件 $\Gamma$，使 (3)、(4) 对所有所需候选成立。其例外可取 $O(R^{-10})$，或任意更高负幂。将 $g^a,B_X^a$ 在坏表都改为零，用同样符号。按给定表的角边缘积定义中间联合测度
$$
      \nu_o=\int\left[1+\rho^{-1}(B_X^a)^{\mathsf T}g^a(Z)\right]
                            p^a_{X_o}\otimes p^a_Z\,d\lambda(a).
$$
两边缘均是真实边缘。用
$$
        b_o=\rho^{-1} E[B_X^a\mid X_o],\quad
        g_o=E[g^a\mid Z],\quad M_o=(\chi/\rho)I_2 ,
$$
后两个条件平均均按真实表和本侧原律。于是 $b_o,g_o$ 均值为零且有 (1) 的确定上界。对 $\nu_o$ 的常数项用[分开两薄面 (9)](surface.md#间距较小的薄片)。乘积项去掉好表截断只付 $C L^2\rho^{-1}\lambda(\Gamma^c)$，不截断时有精确等式
$$
  \int (B_X^a)^{\mathsf T}g^a\,p^a_{X_o}\otimes p^a_Z\,d\lambda(a)
       = \int V^{\mathsf T}U\,p^a_{X_o\cup J}\otimes p^a_{Z\cup I}\,d\lambda(a)
                            \quad\text{投影到 }(X_o,Z).
$$
两组新薄面仍相隔至少 $c l$，即使 $I$ 离 $X_o$ 较近也有此间距。再用一次同一变差界，投影后补回好表截断，得
$$
      \|\nu_o-(1+b_o^{\mathsf T}g_o)\mu_{X_o}\otimes\mu_Z\|_{\rm TV}
                                \lesssim n^{C} R^{-c}.
                                                                    \tag{7}
$$
特别地，在 $Z$ 的真律下，条件平方 Hellinger 的平均至多为此项的固定倍数。这个论证未把条件期望中的实半径和角记录分开。

最后，将原来的条件 Hellinger 误差在给定真实 $Z$ 后对表再平均，用联合凸性。试读均值同样先条件平均，并由 (2) 将 $\chi_a$ 改为 $\chi$。对候选取平均，(2)、(6)、(7) 及坏表项中只在一阶有界的误差可由 $R\ge n^{C_H}$、$H'$ 充分大及 Markov 同时压到 $n^{-H}$ 以下，例外 $O_H(n^{-H})$。其余由 (3) 及条件 Jensen 在 $L^p(\mu_Z)$ 至多
$$
            C_p n^{C(\kappa+\sigma)}(b_D/b_l)^2\,g_l/g_D .
$$
以 $n$ 为底的对数至多
$-k(z)+k(x)-\varepsilon h+O(\epsilon h+\kappa+\sigma)+o(1)$，
由[尺度参数](../enhancement/net.md#尺度与结论)及相对幂。先固定 $\epsilon\ll\varepsilon$，再取 $\kappa\ll\epsilon h$ 及 $\sigma\ll\varepsilon h$，便可取固定大 $p$ 给 (1)。$M_o$ 下界由 (2) 的两份确定定标即得。由 $a_l/a_s\lesssim n^{-\epsilon h/2}$，所需的小比值也成立。
