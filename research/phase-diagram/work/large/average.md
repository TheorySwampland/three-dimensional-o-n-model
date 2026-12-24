# 借远端反射同时展宽三个标签

研究推导，待复核。沿用[加权迭代](bootstrap.md)中三维偶周期极限、$g,G,b,H,L$ 的约定，$\beta\in\mathcal D_N,\ \beta\le NG_0,\ g(a)\ge N^{-20}$。这里始终在未改动的平移不变态中，不需要比较不同图上的反射。取 $H\ge L^{10}$ 以及
$$
       R_{jk}=\frac{N}{g(a)}\operatorname{Cov}(C_{0a},C_{jk}) .
$$
常数可统一取于充分大的 $N$。设 $j,k$ 在 $Q_{c_0 H}$ 中，$c_0>0$ 为充分小的固定常数。写 $\langle x\rangle=1+|x|_\infty$。

## 结论

对每个整数 $2\le s\le H/L^3$，有支撑于 $Q_s$ 的实表 $p_s$，满足
$$
 \begin{gathered}
   \sum p_s=1,\qquad |\nabla^h p_s|\le C_h s^{-3-h}\quad(h\ge0),\\
   \left|f_i-\sum_t p_s(t)f_{i+t}\right|
      \le C\sum_{t\in Q_s}\langle t\rangle^{-1}
                                    |(\mathcal L f)_{i+t}|          \tag{1}
 \end{gathered}
$$
对任意实函数 $f$ 成立，且有
$$
 \boxed{\qquad
        \left|\sum_{u,v}p_s(u-j)p_s(v-k)R_{uv}\right|
                              \le C L^6/s .
 \qquad}                                                            \tag{2}
$$
[仅在两个移动点应用窗口界](bootstrap.md#两个测试)给出 $C/\sqrt s$。这里利用远端 $a$ 的移动，在平移后使原点也成为窗口，故多出第二个因子。

取光滑截断 $\chi_s$，在 $Q_{s/3}$ 上为一，$Q_{2s/3}$ 外为零，差分有相应的尺度界。令 $U=\mathcal L^{-1}$ 的格林核，$p_s=\mathbf1_0-\mathcal L(\chi_s U)$。由格林核差分界及卷积分部立即得到 (1)，有限个小 $s$ 可取 $p_s=\mathbf1_0$。不要求 $p_s$ 非负。

## 单端的三方向内插

设 $F$ 为 $Q_{2c_0 H}$ 内任意有界实读数，$X_a$ 是任一坐标。调整坐标和符号使 $a_1=|a|_\infty$，并取
$$
     v_1=e_1,\qquad v_j=e_1+\epsilon_j e_j,\qquad
           \epsilon_j a_j\ge0\quad(j=2,3).
$$
这是整基。$F$ 的支撑和 $a$ 沿三个法向的投影距离均至少 $cH$。即使先把 $a$ 沿其它两个方向移动至多 $s$ 步仍成立。

对其中一个方向 $v$，记当前远点为 $a'$。用坐标面和面对角面的反射正性，数列
$$
                 \langle F X_{a'+t v}\rangle\qquad(0\le t\le s)
$$
可写为 $\int_{[0,1]}\lambda^{m+t}\,d\sigma(\lambda)$，其中 $m\ge cH$ 且总变差至多 $\|F\|_2$。确实取分离平面，把 $F$ 反射到远端半空间，在该侧使用反射内积。向该侧平移一步为正自伴压缩。自伴性由平移与反射的关系得到，正性来自向该侧移动半步的平面反射，压缩性由反复 Cauchy 和真实 $L^2$ 有界性得到。坐标方向用到整面与半整面，面对角方向的半步把平面方程的常数项改变一。原态由偶周期盒极限得到，具有这些反射正性，见[反射内积的应用](../../../ising-to-o-n/work/continuity/maximal.md)。将 $a'$ 先向回平移 $m$ 步使其仍在这一侧，再用谱定理即可。

置 $n=\lceil100 L\rceil$。按 $\lambda^t=(1-(1-\lambda))^t$ 的前 $n$ 次项获得关于 $t$ 的多项式。对 $0\le t\le s$ 的整数点，尾项积分至多
$$
 \|F\|_2\sum_{h>n}\frac{s^h}{h!}
       \sup_{0\le\lambda\le1}\lambda^m(1-\lambda)^h
      \le \|F\|_2\sum_{h>n}(C s/H)^h\le N^{-80}\|F\|_2.
$$

若 $s\le C_1 n^2$，(2) 已由 $|R_{uv}|\le C$ 得到。其余情形在整数集 $[0,s]$ 上存在权 $l_t$ 使
$$
   P(0)=\sum_{t=0}^s l_t P(t)\quad(\deg P\le n),
                        \qquad |l_t|\le C n^2/s .
$$
确实，区间 Markov 多项式导数界使 $|P|$ 在一段长至少 $cs/n^2$ 的区间上达到最大值的一半。因此评价泛函在离散一范数下的范数至多 $C n^2/s$，用线性泛函延拓即可。依次沿上述三个方向应用该公式，得
$$
 \begin{aligned}
    \langle F X_a\rangle
        &=\sum_h l(h)\langle F X_{a+h}\rangle+O(N^{-70}\|F\|_2),\\
 |l(h)|&\le C L^6/s^3,\qquad \operatorname{supp}l\subset Q_{3s}.     \tag{3}
 \end{aligned}
$$
这里 $l(h)$ 为相应三权之积，前两步带来的绝对和只有对数幂。

## 平移后的三个窗口

在 (2) 中把 $R$ 的分子按 $C_{0a}$ 的 $N$ 个坐标展开，对每一项用 (3)，再把远端平移回 $a$。误差在乘 $N/g(a)$ 后仍至多 $C N^{-45}$。主项为
$$
 \frac N{g(a)}
  \sum_{h,x,y}l(h)p_s(x+h-j)p_s(y+h-k)
                            \operatorname{Cov}(C_{-h,a},C_{xy}).
$$
$h,x-j,y-k$ 均只须在 $Q_{5s}$ 中取值。把 $p_s$ 以边长 $32s$ 周期化，在上述取值内无混叠。它的离散 Fourier 展开的系数绝对和至多 $C s^{-3}$，因为由 (1) 分部四次可将频率标号 $m$ 对应系数估为 $C s^{-3}\langle m\rangle^{-4}$，取中心代表即可。

展开两份 $p_s$ 后，每项均是三个相互分离的权函数的积。把 $s^{-3}$ 纳入各自的 $x,y$ 窗口，它们的绝对值权范数至多 $C s^{-1/2}$，$h$ 窗口的绝对值权范数至多 $C L^6 s^{-1/2}$。这是用到局部 $g(z)\le C/\langle z\rangle$ 在 $|z|\le 20s$ 成立，由[旧窗口的点态比较](../../../ising-to-o-n/work/phase-diagram/mass.md#一结论)得到。三个窗口内每点与 $a$ 的二点都至多为 $C g(a)$，由同文第二节的局部比值界。故由[保留远腿的点积累积量 (2)](cumulant.md#结论)取 $k=2$，每项连同 $N/g(a)$ 后至多为 $C L^6/s$ 乘剩余系数。复权分成实虚两部即可。剩余系数绝对和有界，得到 (2)。
