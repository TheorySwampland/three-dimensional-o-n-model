# 真实整面转移中偶磁词的算子范数

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$。用[时间零整面](../../ising-ii/plane.md)的一步正转移 $A$，直接在真格点上估计一枚偶磁词，允许两端是任意平面向量，格点外态无需由有限磁词生成。方法是把中心化写成双副本差的压缩，再把[双副本消去](../concentration/parity.md)用在转移矩阵的高次迹上。整个估计不需要热迹的尺度一致上界。

## 未取格距极限的结论

用单分量记号
$$
     g(j)=\langle s_0^1s_{j e_0}^1\rangle,\quad
     X_M=\sum_{|x|_\infty\le M}\langle s_0^1s_x^1\rangle,\quad
     a_M=(X_M/M^3)^{1/2}.
$$
$e_0$ 为时间轴。取整数 $1\le M\le L/2$，在 $Q_M$ 内作实或复偶磁词 $F$，次数至多 $d$。每腿用 $s_x^j/a_M$ 作有界系数的归一求和，即系数绝对值至多 $C M^{-3}$。允许改成若干个点值，条件是同词中任两点腿相距至少 $c M$。还可取这类词的线性组合，系数绝对和至多常数。所有常数可依赖这些固定参数。

用 $\pi$ 表整面边缘，$X(t)$ 为第 $t$ 层的完整自旋。定义 $L^2(\pi)$ 上的有界算子
$$
     \langle u,B_L(F)v\rangle
                =\mathbb E[\overline{u(X(-L))}\,F\,v(X(L))].
$$
故 $B_L(1)=A^{2L}$。记
$$
              S(M,L)=a_M^{-2}\sum_{j\ge1}g(jL).
$$
此数由[普通二点严格幂上界](../../large-charge/magneticpower.md)有限。则
$$
  \boxed{\quad
      \|B_L(F)-(\mathbb E F)A^{2L}\|
              \le C_d S(M,L)(1+S(M,L))^{d/2-1}.
           \quad}                                                    \tag{1}
$$
这里 $d\ge2$ 可取偶数。即使横截面无限，仍是完整算子范数。

特别地，若 $L$ 取[有两侧比较的非高斯半径](../../non-gaussianity/selection/anchor.md)，则对所有 $1\le M\le L/2$ 有
$$
             \|B_L(F)-(\mathbb E F)A^{2L}\|
                         \le C_d a_L^2/a_M^2\le C'_d M/L .           \tag{2}
$$
只用 $X_{jL}/X_L\le Cj^{2-\eta}$ 和 $g(jL)\le C X_{jL}/(jL)^3$ 即得行和界，末步是[滑动红外](../../infrared/scale.md)。第一项保留了实际磁化率比，严格超过一次的改进见后文。

## 固定自由横截面

先取有限横截面 $W$，外边自由，时间双向无限。整面核对称、严格正且连续，正定性由各跨层边的非负 Fourier 系数得到。记 $T$ 为除去最大特征值的转移，$\Omega$ 为正单位主特征向量。它是 Hilbert–Schmidt 算子，特征值一简单且其它特征值至多某个 $\rho_W<1$。按 $\Omega$ 变换可与平稳整面 Markov 算子幺正识别。下文仍以 $B_L$ 记该有限横截面的块算子。它按原转移核在时间 $[-L,L]$ 内积分，中间插入 $F$。

在两个独立副本上定义
$$
           D=B_L(F)\otimes T^{2L}-T^{2L}\otimes B_L(F).
$$
压缩第二副本至 $\Omega$ 给出 $B_L(F)-\langle\Omega,B_L(F)\Omega\rangle T^{2L}$。若 $n$ 是正偶数，
$$
 \begin{aligned}
       \|D\|^n&\le\operatorname{Tr}(D^*D)^{n/2}\\
        &=(\operatorname{Tr}T^{2nL})^2
          \mathbb E_{W,2nL}^{\otimes 2}
           \prod_{j=1}^n\big(F_j^{(1)}-F_j^{(2)}\big),               \tag{3}
 \end{aligned}
$$
期望取时间周期为 $2nL$ 的真实自旋图。偶数个块顺次拼接，每隔一块将 $F$ 反射并共轭，记为 $F_j$。先按核的乘法写迹，再合回边权即得 (3)。块算子有界且 Hilbert–Schmidt，因其核被 $\|F\|_\infty T^{2L}$ 控制。每个固定 $W,M,L$ 先送 $n\to\infty$，迹前因子趋于一。

在此周期图上，相距 $k$ 层的两点函数，$0\le k\le nL$，与同一自由横截面双向无限柱上的两点相差至多 $C_W\rho_W^{nL-2}$。确实用
$$
  \operatorname{Tr}(T^{2nL-k}S_1 T^k S_2)/\operatorname{Tr}T^{2nL}
$$
表示，$S_1,S_2$ 为范数至多一的单点乘子。把较长的一段换为 $|\Omega\rangle\langle\Omega|$，迹范数误差至多 $\rho_W^{nL-2}\|T\|_{\rm HS}^2$。分母同理。无限柱上的两点又由自由耗尽和 Ginibre 比较受全格自由态控制。这一步容许 $C_W$ 很大，不对 $W$ 作一致的谱隙或混合假设。

## 每块至少两条外腿

对 (3) 的每组使用[双副本式 (1)](../concentration/parity.md#双副本差)。先取单项式，对每条腿的系数用绝对值，再按线性展开处理任意有限组合。常数项在副本差内消失。得到一组完美配对的上界，每块至少有两条腿与别块配对。每个配对边的费用是两腿取绝对权的磁二点，另有可吸收到 $C_d^n$ 的常数。

* 同块边的费用至多固定常数加 $O_{W,M,L}(\rho_W^{nL-2})$。窗与窗、点与窗用盒和，点与点用间距及轴向上界。
* 与给定一条腿相配的全部异块腿费用之和，至多
  $$
              s_n=C_d S(M,L)+O_{W,M,L}(n\rho_W^{nL-2}).
  $$
  的确两个块在环上的指标距离为 $j\ge1$ 时，任意两点的时间循环距离至少 $2Lj-2M\ge jL$。每种距离至多有两块，故用轴向上界即可。

所有配对至少有 $n$ 条异块边。若 $s_n\le1$，将异块费用先除以 $s_n$。于是每条腿对其余全部腿的费用行和至多固定常数。每次选第一枚尚未配对的腿，向所有可选的另一腿求和，迭代至多 $dn/2$ 次，总上界至多 $C_d^n$。恢复异块费用得到额外因子 $s_n^n$。若 $s_n>1$，直接用原行和至多 $C_d+s_n$，得上界 $C_d^n s_n^n(1+s_n)^{(d/2-1)n}$。零异块费用时由消去直接为零。因此取 (3) 的 $n$ 次方根并送 $n\to\infty$，已得 (1) 在所有固定有限自由横截面上的结论，右端用全格自由二点。

最后令横截面按正方形耗尽。对任何两个有界连续平面柱函数，范数和块配对都由自由态有限窗收敛。可先固定横截面再取无限柱，因为所有余弦 Fourier 矩在自由耗尽中同向单调。由平面柱函数稠密和整面 Markov 性，得 (1)。

## 两端能量截止

写格距 $1/R$，$H_R=-R\log A$，$E_R(\lambda)=\mathbf1_{[0,\lambda]}(H_R)$。对任意 $L$ 大于插入的时间支撑半径，定义有两端截止的插入
$$
        C_{R,\lambda}(F)= E_R(\lambda) A^{-L}
                                  B_L(F) A^{-L} E_R(\lambda).
$$
负幂只在指定能带上使用，由 Markov 性得结果与 $L$ 无关；$C_{R,\lambda}(1)=E_R(\lambda)$。特别
$$
       \|C_{R,\lambda}(F)-(\mathbb E F)E_R(\lambda)\|
           \le C_d e^{2\lambda L/R} S(M,L)(1+S(M,L))^{d/2-1}.        \tag{4}
$$
这里的外向量可任意依赖格距及 $F$，并未要求它们在磁场重构中有极限。

沿[保留两侧比较的严格复返选列](../../non-gaussianity/selection/power.md#还可保留格点的两侧估计)，取 $R$ 为上述锚点，连续二点在小端为 $|x|^{-q+o(1)}$，$1<q<2$。对任意固定 $0<\delta\le1$，取 $L=\lfloor\delta R\rfloor$，$M$ 与 $rR$ 同阶，先送 $R\to\infty$ 再送 $r\downarrow0$。归一化二点分离点收敛和锚点向外的严格幂界给
$$
 \begin{aligned}
      \limsup_R S(M,L)
          &\le C\, r^{q+o(1)} \sum_{j\ge1} G_*(j\delta e_0)\\
          &\le C_\epsilon\,r^{q-\epsilon}\delta^{-q-\epsilon}.        \tag{5}
 \end{aligned}
$$
$G_*$ 为盒单位的连续单分量二点。第一步对每个固定 $r,\delta$ 使用支配收敛，因 $j\delta\ge2$ 的尾部有 $C_\delta j^{-1-\eta}$ 上盖，且 $a_M^2/a_R^2=r^{-q+o(1)}$ 由盒质量收敛。第二步用两端指数，$j\delta\le1$ 求 $C_\epsilon(j\delta)^{-q-\epsilon}$，余下求 $C_\epsilon(j\delta)^{-q+\epsilon}$，取 $\epsilon<q-1$。因此即使 $\lambda=r^{-\theta}$，只要 $0\le\theta<1$，可取 $\delta=r^\theta$，(4) 的中心化上界仍是
$$
                  O_\epsilon(r^{(1-\theta)q-\epsilon}) .             \tag{6}
$$
此处的 $\epsilon$ 可先在 (5) 缩小。以上不要求 $R$ 的全部向内格点历史有严格超过一次的盒质量增长。

它给出[单个小磁词的微分图](packet.md)所需的真格点算子估计。
