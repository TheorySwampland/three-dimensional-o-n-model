# 两段独立同律长度的平面磁化差

**条件定理，待复核。** 固定三维最近邻零场自由 XY 在 $\beta_\chi$ 的一份[非高斯双向复返场](../../non-gaussianity/recurrence/strict.md)，$1<p<2$。以下只读**真实欧氏平面磁化差的方差**，选长短不等的两段，允许两长度独立同律。给出一个线性的单侧格点条件，成立即得同一份场的无接触纯幂二点。未从原格证明该单侧条件。

## 一条原格不等式

用[相邻平面的记号](determinant.md#格点上的量)。对非负整数 $n$ 置
$$
     B(n)=\lim_{D\uparrow\mathbb Z^2}
       \frac1{|D|}\operatorname{Var}
               \sum_{z\in D}(s^1_{n,z}-s^1_{0,z}),\qquad B(0)=0 .
$$
$D$ 按正方形穷竭。即 $B(n)=\tfrac12\sum_{0\le i,j<n}h_{i-j}$，有限，$B$ 递增且凹，由[平面和的正转移表示](../../infrared/scale.md#频率比较)对差取极限即得。

令 $R\to\infty$ 为所取场的逆格距。任取 $[0,\infty)$ 上光滑、紧支、非负、不增的实函数 $k$，$k(0)=1$。取两个独立同律的非负整数 $N,N'$，分布由
$$
                 \Pr(N>j)=k((j+1/2)/R),\qquad j\ge0
$$
给出。概率是长短的选择，不对原场重新加权。若对每个 $k$ 有
$$
 \boxed{\quad
      \liminf_R
        \frac{\mathbb E[ N B(N)-\tfrac12(N+N') B(|N-N'|)]}{X_R}
                                     \ \ge\ 0 ,
 \quad}                                                             \tag{1}
$$
则场的二点为 $C\delta_{ij}|x-y|^{p-3}$。用 $\mathbb E[N B(|N-N'|)]$ 代替负项不改值。反过来，这份场的纯幂二点给 (1)。$X_R=\sum_{|x|_\infty\le R}G(x)$ 只确定单位。

## 段长的配对

用符号 $D_j$ 表示平面增量，协方差固定为 $\langle D_i,D_j\rangle=h_{i-j}$，无须使整平面磁化本身平方可积。置
$$
      S_n=\sum_{j=0}^{n-1}D_j,\qquad
      T_n=\sum_{j=0}^{n-1}(j+1/2)D_j .
$$
有
$$
 \begin{aligned}
 \langle S_m,S_n\rangle&=B(m)+B(n)-B(|m-n|),\\
 \langle S_m,T_n\rangle+\langle T_m,S_n\rangle
          &= mB(m)+nB(n)-(m+n)B(|m-n|).
 \end{aligned}                                                       \tag{2}
$$
第一式由增量平稳。第二式把 $T_n$ 写成 $n S_n$ 减去 $S_j$ 在 $[0,n]$ 的梯形和。对 $m\le n$，$B(|m-j|)$ 在 $[0,n]$ 的梯形和等于 $B$ 在 $[0,m]$ 和 $[0,n-m]$ 上的和，$B(|n-j|)$ 在 $[0,m]$ 的梯形和是 $B$ 在 $[n-m,n]$ 上的和，逐项相消即得。因 $N,N'$ 独立同律，(1) 分子正是
$$
   \left\langle\sum_{j\ge0} k(t_j) D_j,\
                  R\sum_{j\ge0} t_j k(t_j) D_j\right\rangle,
                  \qquad t_j=(j+1/2)/R .                            \tag{3}
$$

取[平面差的极限谱](ramp.md#频率权重) $h(E)=E^2\Phi(E^2)$，令
$$
          f(E)=\int_0^\infty e^{iEt}k(t)dt .
$$
(1) 等价于对所有上述 $k$ 成立
$$
              Q(k)=\int_0^\infty h(E)
                            \Im(\overline{f(E)}f'(E))dE\ge0 .        \tag{4}
$$
这里没有 (2) 中段中点的离散误差。将 (3) 除以 $R^2 h_{\rm lat}(1/R)\asymp X_R$，用实偶平面谱，得到
$$
      \frac1\pi\int_0^{\pi R}
        \frac{h_{\rm lat}(E/R)}{h_{\rm lat}(1/R)}
             \Im(\overline{f_R(E)}f_R'(E))dE,\qquad
      f_R(E)=R^{-1}\sum_{j\ge0} k(t_j)e^{iEt_j}.
$$
谱比至多 $C\max(1,E^2)$，因 $h_{\rm lat}$ 对 $2-2\cos\omega$ 单调而其商反向单调。对 $1\le E\le\pi R$ 有
$$
  f_R(E)=\frac{i k(0)}{2R\sin(E/(2R))}+O_k(E^{-2}),\qquad
  f_R'(E)=
      \frac{-i k(0)\cos(E/(2R))}{4 R^2\sin^2(E/(2R))}+O_k(E^{-3}).
$$
确实，从窗减去常数 $k(0)$ 在正半轴上的阶梯，后者用 Abel 和计算。剩余窗在零处消失，乘 $t$ 后连一阶导数也消失。延至负轴为零，二阶或三阶差分绝对和分别为 $O(R^{-1}),O(R^{-2})$，再用单位步 Fourier 差分即可。常数或线性尾在非零频率只按 Abel 和解释。两项主部都为纯虚，故乘积虚部至多 $C_k E^{-4}$。这使上述积分有一致可积上盖，原点附近直接用有界支撑，送极限即得 (4)，只差整体正系数 $1/(\pi h(1))$。

## 递减的实窗如何接上外因子

令 $O_0$ 为[半平面因子](ramp.md#半平面因子)中把 $m_0(t)$ 改成 $L(t)=\log h(e^t)$ 所得的函数，故 $|O_0(E)|^2=h(E)$。相应辐角 $\theta_0$ 与原来的 $\theta$ 只差常数。置 $Y(u)=O_0(e^u)f(e^u)$，则
$$
              Q(k)=J(Y)=\int_\mathbb R
                     [\Im(\overline Y Y')-\theta_0' |Y|^2]du.       \tag{5}
$$
$Y'$ 取对数频率导数。式 (4) 可延拓至实轴非负半边光滑、指数衰减且各阶导数也指数衰减的非负不增窗，不指定 $k(0)$。取正倍数并乘以不增光滑截尾即可。分部积分给与上节相同的高频上盖，或用 $h(E)=E^{2-p+o(1)}$ 及 $p>1$ 直接控制。

关键是 $J$ 的一个统一有界试窗可在原时间上做成**严格递减**。令
$$
          A(z)=1/O_0(iz),\qquad \Re z>0.
$$
它有 Stieltjes 表示
$$
            A(z)=\int_{(0,\infty)}\frac{d\rho(\lambda)}{z+\lambda}.
                                                                         \tag{6}
$$
为证，先以正离散谱逼近 $h$，按[零极点交错](determinant.md#对数系数的正表示)，$h(E)$ 是若干个 $(E^2+r_j^2)/(E^2+s_j^2)$ 的乘积乘正常数，$0\le r_1<s_1<r_2<s_2<\cdots$，允许末个分母省略。这时 $A$ 是相应的 $(z+s_j)/(z+r_j)$ 的乘积乘正常数，末个分母若在 $h$ 中省略则此处末个分子省略。此式由单因子 $\log|r-iE|$ 的 Poisson 公式得到，且在正实 $z$ 取正值。交错性给所有留数为正，常数项非负。取 $h(1)$ 归一，对数由 $C+2|\log E|$ 控制，故右半平面内 $A$ 收敛。以 $A(1)$ 控制紧化测度 $(1+\lambda)^{-1}d\rho$ 的质量。在两端由 $A(r)\asymp h(r)^{-1/2}$ 及 $h(r)=r^{2-p+o(1)}$ 排除无穷端的常数和零点处的极点，得到 (6)。

令 $A_M$ 限制 (6) 到 $[1/M,M]$，取
$$
   k_M(t)=\int_{[1/M,M]}e^{-t\lambda}d\rho(\lambda),\quad
   Y_M(u)=\frac{A_M(-ie^u)}{A(-ie^u)}.
$$
于是 $k_M$ 为所许的严格递减正窗（$M$ 足够大），且
$$
       Y_M\to1\text{ 于局部 }C^1,\qquad
       \|Y_M\|_\infty+\int_\mathbb R|Y_M'|du\le C,\qquad
                       |J(Y_M)|\le C.                               \tag{7}
$$
证明中间一式，只需看截取低于某门槛的比值 $A_{\le b}/A$。它仍为 Stieltjes 函数，在正实半轴介于零和一。对离散测度，分母在相邻极点之间的零点处导数为负，所取前段的和在零点处非正，故比值的留数非负。两端有界，常数项非负。一般测度分别逼近截取的两段即可。于是该比值是常数及 $\lambda/(\lambda+z)$ 的总质量不超过一的正混合。在 $z=-i e^u$ 上每项模至多一，导数绝对积分至多 $\int_0^\infty \lambda\,dE/(\lambda^2+E^2)=\pi/2$。两段作差得中式。局部收敛由 (6) 支配，最后一式对 (5) 的势项分部即可，$\theta_0$ 有界且每个固定 $M$ 的 $Y_M$ 两端趋零。

## 在返回位置作局部扰动

若 $h$ 不是纯幂，则存在一个实 $v\in C_c^\infty((0,\infty))$，积分为零，满足
$$
    c:=\int_\mathbb R\theta_0'(u)
             \Re\big[O_0(e^u)\widehat v(e^u)\big]du>0.              \tag{8}
$$
确实若没有，则取反号也无，按[高斯极化的末步](ramp.md#宽窗与一枚窄窗)，只要能以这种测试逼近 $G_{1,a}/O_0$ 即得 $\theta_0'=0$ 及纯幂。该函数的逆变换为实正时间 Schwartz 窗，在原点平坦且积分为零。截尾后减去一个固定紧支窗以补回零积分，在 Schwartz 拓扑收敛。近零的 Fourier 值有 $O(E)$ 上盖，保证 (8) 的积分收敛。

取归一形状复返 $s_j$，即
$$
             h_j(E)=h(e^{s_j}E)/h(e^{s_j})\to h(E)/h(1),\qquad
                          |s_j|\to\infty .
$$
同一公式适用于一切对数导数。由[外因子公式 (3)](ramp.md#半平面因子)，辐角及其导数也复返。以下取 $h(1)=1$。置
$$
 v_j(t)=\frac{e^{s_j}}{\sqrt{h(e^{s_j})}}v(e^{s_j}t),\qquad
 P_j(u)=O_0(e^u)\widehat v_j(e^u).
$$
则 $|P_j|+|P_j'|\le C_v e^{-|u-s_j|}$，因为 $\sqrt{h_j(E)}\le\max(1,E)$，$\widehat v(0)=0$，且 $L',\theta_0'$ 有界。由 (7)、(8)，对每个固定 $j$ 先送 $M\to\infty$，再送 $j\to\infty$，有
$$
           \lim_j\lim_M J(Y_M,P_j)=-c ,
$$
其中用实极化。导数项合成 $\int\Im(\overline{P_j}Y_M')$，在 $M\to\infty$ 时由局部收敛及总变差界趋零。势项换元 $u\mapsto s_j+u$ 后用上述指数上盖即可。

还需对 $k_M$ 保持单调。记 $k_\infty(t)=\int e^{-t\lambda}d\rho(\lambda)$ 于 $t>0$。对每个 $t>0$ 有
$$
   \sqrt{h(e^{s_j})}\,e^{-s_j}k_\infty(e^{-s_j}t)\longrightarrow
                         k_\infty(t)
                     \quad\text{于局部 }C^1 .
$$
左侧 Laplace 变换是 $\sqrt{h(e^{s_j})}A(e^{s_j}z)$，由 $h_j$ 的收敛和外因子积分取极限即为 $A(z)$。紧化的 Stieltjes 测度按 (6) 收敛，因为变换唯一确定测度，常数和零点极点也由同一变换唯一确定。测试 $(1+\lambda)e^{-t\lambda}$ 及其各阶 $t$ 导数便给上式。$k_\infty,-k_\infty'$ 在 $v$ 的支撑上都有正下界。

现在任取 $n$ 个充分靠后的 $s_j$，彼此距离充分大使 $v_j$ 的时间支撑互离，且距离至少一。对这有限组再选 $M$ 充分大。由刚才的收敛，有与 $n$ 无关的 $\delta_0>0$，使
$$
                 k_M+\delta\sum_j v_j
$$
在 $0<\delta\le\delta_0$ 时非负不增。另一方面 $J(Y_M,P_j)\le-c/2$，而 $|J(\sum_j P_j)|\le C_v n$ 由指数上盖求和。代入 (5) 得
$$
                   0\le C-c n\delta+C_v n\delta^2 .
$$
先取充分小的固定 $\delta$ 再增大 $n$ 得矛盾。因此 (1) 迫使纯幂。此法并不要求同一尺度的未归一振幅回到原值。保持任意固定有限阶的交替导数符号也可以用同一扰动，因 $(-1)^l k_\infty^{(l)}$ 在时间紧段都严格正，此时可直接以指数衰减窗作检验。

## 纯幂的反向

若 $h(E)=C E^{2-p}$，则 $\theta_0$ 常数。$O_0(z)$ 是 $(-iz)^{1-p/2}$ 的正常数倍。对 (4) 的窗，$O_0 f$ 在上半平面解析且在实频率上平方可积，因 $1<p<2$。其逆变换支在正时间。Parseval 给 (5) 为其逆变换以时间加权的平方积分乘正常数，故非负。为避免对零频的一阶导数使用平方可积，可以先把实频率移至 $E+i\epsilon$，以时间指数衰减保证 Parseval，再送 $\epsilon\downarrow0$。对称性使全频积分为正半频的两倍，近零可由 $C|E|^{1-p}$ 控制，高频由分部积分一致控制。于是 (1) 对这份磁场确为充要检验。

(1) 仍是尚待证明的格点输入。固定长度并不足够，因 $N$ 确定时左侧分子自动非负，检验真正需要长短混合。
