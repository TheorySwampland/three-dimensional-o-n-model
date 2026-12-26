# 在两条接入臂的真实质量下平均终点壳

**研究推导，待复核。** 取[同臂有序二访](center.md#结论)的全部条件。三维零场最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点及原温度的周期极限、W 和[双弱端放大](../frame/zoom.md#结论)的共同子列，$3/2<\rho<2$。仍假定两外点直接相连的桥在每个固定内盒的二次定标时间除以真实双臂单位后趋零。两外点可重合。

## 上界

给紧盒 $D$，取与其有正距的非负光滑内窗 $f_0$，连续积分为一。在 $D$ 上用[单臂调零](../frame/zero.md#单臂与双臂)以此窗定义的 $A_i,C_i$。以 $d\ell(i)$ 表 $r^{-3}$ 乘格点计数，$y_i$ 是放大后的内坐标。对任意非负光滑 $\psi$ 紧支于 $D$ 内部，
$$
       \boxed{\qquad
       \limsup\int_D\psi(y_i) C_i\,d\ell(i)
                           \le 4\alpha\int\psi .
              \qquad}                                             \tag{1}
$$
$\alpha$ 是[磁链](../tensor/apply.md#结论)的时间系数。若在所取列上另外给出 $C_i\le A_i+o(1)$，误差允许按 $d\ell$ 的一次绝对均值，则
$$
             C_i,\ A_i\to4\alpha,\qquad B_i,\ B'_i\to 2\alpha
                       \quad\text{于局部一次绝对均值}.             \tag{2}
$$
$B_i,B'_i$ 是分别取两根外腿的单臂系数。确实这些量有统一上界，$A_i,B_i,B'_i$ 有正底。[调零不等式 (1)](../frame/zero.md#单臂与双臂)给 $C_i\ge2\sqrt{\alpha A_i}-o(1)$，故在误差趋零的任一格点聚点 $C\ge4\alpha$。再用 (1) 和[取等条件](../frame/zero.md#上端取等的限制)，每个局部测度极限只能支在所写取值上。证明 (1) 本身无需 $C_i\le A_i+o(1)$。

## 先分开同臂的终窗

记 $m$ 为同一双臂单位，实际用各自参考窗时单位之比趋一。用[两枚标记的终窗](discriminant.md#两个终窗)的 $\Pi(f,l)$ 记两条同表指定臂，第一条从 $w$ 去 $f$，第二条从 $w'$ 去 $l$。取两座有正距的内紧盒 $I,J$，$i,j$ 分别在其中，令
$$
    W_{ij}(f,l)=\frac4{m b^2}
       \left[\int T^1_{i\to j}\,d\Pi(f,l)
                    +\int T^2_{i\to j}\,d\Pi(l,f)\right],
                  \qquad b=b_r .
$$
即在通向 $f$ 的那条臂上按 $i,j$ 顺序实际标记。设 $f,l$ 是与两盒均有正距的固定实光滑紧支磁窗，记 $p_j(f)=V(j,f)/\sqrt{g_r}$。对固定的非负非零参考窗 $F_0$，支撑也与两盒有正距，有
$$
     W_{ij}(f,l)
          \ \simeq\ \frac{p_j(f)}{p_j(F_0)}\,W_{ij}(F_0,l).          \tag{3}
$$
这里 $\simeq$ 是逐点绝对误差按 $d\ell(i)d\ell(j)$ 积分趋零。

沿用[两个独立实窗的选择](discriminant.md#从实第三色取得两个任意窗口)，改用磁源
$$
           H=\bar z_a+Z_c,\qquad R=a+\mathrm i\sqrt2 c .
$$
$Z$ 是第三实色，$c$ 实。此处只开负磁源和第三色源。用该文的 $\Phi_i,n_j$，
$$
             M_1(H)=\langle\Phi_i n_j e^H\rangle/\sqrt{g_r},
                   \qquad M_2(H)=\langle\Phi_i n_j^2e^H\rangle/b .
$$
对 $\Re a\ge0$ 仍有 $\Re(M_2\overline{M_1})\ge0$。沿该文允许取极限的格点列，$M_2$ 的常数项消失，并有
$$
 \begin{aligned}
     [t]M_1(tH)&=A_i p_j(R)+U_{ij}(a),\\
     [t^2]M_2(tH)&=\alpha A_i p_j(R)^2+
                        W_{ij}(R,a)+J_{ij}(a,a).
 \end{aligned}                                                      \tag{4}
$$
右边取聚点，$U_{ij}$ 是一份非负线性读数，$J_{ij}$ 是二次读数。为核对，$n_j$ 去源给 $R$，外端去源给 $a$，$\bar z_i$ 不能直接到源。第一行两外端同接 $i$ 后的 $j$ 腿给[第三色一次导数](azimuth.md#结论)，其余项中 $j$ 接 $i$，一枚外端去源。第二行的第一项按[末图一访](passive.md#结论)取得，直接桥经过两处的读数由稀疏性删去。若标记在弱臂上，只能按 $i,j$ 先后到源，另一臂去 $a$，给中间项。两处互接成圈时两枚外端各去 $a$，故末项与 $R$ 无关。各固定内窗及其有号组合的系数均有[分离上界](pinned.md#两枚互离标签)。

给两个独立实窗 $l,f$，令 $a=\epsilon F+\mathrm i l,\ c=(f-l)/\sqrt2$，$F$ 是共同非负非零包络。照[线性核的限制 (4)](discriminant.md#从实第三色取得两个任意窗口)，先取极限，再用小正 $t$，最后令 $\epsilon\downarrow0$，得
$$
 A_i p_j(f)+U_{ij}(l)=0\quad\Longrightarrow\quad
        \alpha A_i p_j(f)^2+W_{ij}(f,l)+J_{ij}(l,l)\le0 .
$$
第一行在 $(F,F)$ 的值严格正，因 $A_i,p_j(F)>0$。固定 $l$ 后总可用 $F_0$ 的倍数使上式条件成立，且可在 $p_j$ 的核中任意平移 $f$。故 $W_{ij}(\cdot,l)$ 正比于 $p_j$。各系数有界，$p_j(F_0)$ 有正底，按聚点判据得 (3)。

令 $C(x)$ 是 $C_i$ 沿任一子列取得的弱星极限，格点用小方格延拓。它非负，局部有界。可以同时取逐步扩大的内紧集，其局部极限不依赖所用的非负参考窗。确实[单对磁响应 (1)](../blocktilt/rank.md#结论)给出 $C_i=A_i d_i+o(1)$，$d_i$ 与终窗无关，$A_i$ 所用单位 $m$ 仅相差趋一的比例。

若 $l$ 非负非零，先在 (3) 直接用 $l$ 作参考窗。对 $(l,l)$ 用[同臂二访 (1)](center.md#结论)及齐次性，得
$$
 W_{ij}(f,l)\,d\ell(i)d\ell(j)
     \ \longrightarrow\
       2\alpha C(x)G(x-y)(G*f)(y)\left(\int l\right)\,dx\,dy        \tag{5}
$$
于分离区域的弱收敛。这里 $p_j(f)/p_j(l)$ 一致趋于相应的连续函数，可先用连续乘积测试，再作有限和逼近。(5) 也按线性延至有号窗。

## 把真实终点留在测度中

现在固定一枚非负光滑窗 $l$，支撑离 $D$ 有正距，积分一。对 $\psi$ 如 (1)，给两臂测度
$$
           \frac1{2m}\left[
                 d\Pi(\psi,l)\big|_{\rm 第一臂}
                       +d\Pi(l,\psi)\big|_{\rm 第二臂}\right]
$$
记积分为 $\mathbb E_r$。它是有限测度上的未归一积分。保留所选臂的实际终点 $a$ 和定标占时 $L(dx)$，后者在格点的质量是 $T_i/(r^3 b)$。$\mathbb E_r 1\to\int\psi$，由[真实双臂质量](../frame/rare.md#接口)及两种配法求和。则
$$
 \begin{aligned}
     \mathbb E_r[\delta_a(da')L(dx)]
        &\to \tfrac14 C(x)\psi(a')G(x-a')\,da'\,dx,\\
     \mathbb E_r[\delta_a(da')L_{<}(dx\,dy)]
        &\to \tfrac\alpha4 C(x)\psi(a')G(x-y)G(y-a')\,da'\,dx\,dy .
 \end{aligned}                                                       \tag{6}
$$
$L_{<}$ 是有序两次标记。第一行在 $x$ 与终点分离时使用，第二行先在三个位置两两分离时使用。第一行用[扣掉直配后的两臂一访 (6)](../blocktilt/rank.md#扣掉直配后的两臂一访)，第二行用 (5)，两种编号的系数分别除以四和八。给终点乘光滑测试就是更换 $\psi$。在满足分离条件的固定紧集上，可用小盒乘积的有限和逼近任意连续测试，所需质量界由[双臂高矩](limb.md#结论)给出。

第二行还允许 $x,y$ 靠近，只须都与终点保持给定正距。确实[双臂分格](limb.md#分格)中的大奇数阶 $k$ 满足 $\gamma=k(3-\rho)-3-3\rho>0$，在宽度 $d$ 的格胞上有
$$
       \limsup_r\mathbb E_r
           \max_{\text{格胞 }E} L(E)^k\lesssim_k d^\gamma .
$$
这是在所给两臂表上把格胞内第 $k$ 次幂求和后的递推停在宽度 $dr$，$d$ 此处指内坐标宽度。故两处位置之距至多 $d$ 的质量由总时间乘有界多个最大胞时间控制，再由 Cauchy 消去。参考端由 $G$ 局部可积也无对角质量。两个次序相加即给 $L(dx)L(dy)$ 的公式，包括在同一停留内按两份时间单纯形分割的情形。

## 终点附近的薄壳

改用[单臂壳平均](../saturation/weak/shell.md#取壳)，这里只需 (6) 及二次矩。取支在 $1<|z|_2<2$ 的非负径向光滑概率密度 $\varphi$，令
$$
      \varphi_s(z)=s^{-3}\varphi(z/s),\quad
      I_s=\int \varphi_s G,\quad
      Z_s=\frac{\int\varphi_s(x-a)L(dx)}{\alpha I_s}.
$$
取 $s$ 小至相关壳都在 $D$ 内。沿一列 $s\downarrow0$ 有
$$
        I_s\gtrsim s^{-1},\qquad
        s^{-3}\int_{|x|\le4s}G(x)\,dx\lesssim I_s .                \tag{7}
$$
第一式只用正 Yukawa 混合有一份有限质量区间的非零权。第二式用宽纪录上的[普通增长](../twoplane/regular.md#结论)，使 $G(t)\lesssim t^{-\rho}$ 于 $0<t\le1$。取 $\rho<\rho'<3$，令 $2s$ 在所有不超过它的二进数中使 $t^{\rho'}G(t)$ 最大。此列无穷，因该量在零处趋零。径向单调给 $I_s\ge G(2s)$，在 $2s$ 内以 $\rho'$ 次幂上控，积分即得 (7)。

由 (6)，写 $m_s=\lim_r\mathbb E_r Z_s$，有
$$
       m_s\longrightarrow M:=\frac1{4\alpha}\int C(x)\psi(x)\,dx,
         \qquad
       \sup_s\lim_r\mathbb E_r Z_s^2<\infty .
$$
第一项用 $\varphi_s G/I_s$ 是近似恒等核，作用在光滑 $\psi$ 上。第二项先对两种次序中靠前的标记积分，由 (7) 控制
$\int \varphi_s(x-a)G(x-y)\,dx\lesssim I_s$ 于 $|y-a|\le2s$，再积分剩余的核。

固定外壳 $t$，则
$$
              \lim_{s\downarrow0}\lim_r\mathbb E_r Z_t Z_s=m_t .
$$
确实先标外壳、再标内壳时，先对内壳的 $\varphi_s(y-a)G(y-a)/I_s$ 积分，把 $G(x-y)$ 换为 $G(x-a)$，因 $t$ 固定而一致成立。反序时先标的内壳与外壳有固定正距，故该项至多为 $C_t/I_s$。

从 (7) 的序列再选 $s_j$，让每个新壳与此前各壳的极限交叉矩和相应 $m_{s_k}$ 的差至多 $2^{-j}$。令 $\overline Z_n=n^{-1}\sum_{j\le n}Z_{s_j}$。先固定 $n$ 取格距极限，再送 $n\to\infty$，一次矩和二次矩都趋于 $M$。后者的同壳项至多 $O(1/n)$。在原有限测度上应用 Cauchy，得到
$$
                        M^2\le M\int\psi .
$$
这就是 (1)，包括 $M=0$ 的情形。此处不需要预设终点处的时间密度存在，也未由壳平均推断它是一个指示函数。
