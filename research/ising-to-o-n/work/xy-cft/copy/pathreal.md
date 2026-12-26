# 只取重复一类内移的实空间交

**条件定理，研究推导待复核。** 假设三维自由零场 XY 在 $\beta_\chi$ 有 [W](../normalization.md)。用[分段内移](path.md)的 $\mathcal M,J,\Delta_W,V_r,H_0,U_b(t),\tau_t,F_b^0(t)$，取闭实子空间
$$
    E_W=\overline{\mathcal M_{\rm sa}\Omega},\qquad
    B_b(t)=J U_b(t)^* J U_b(t)
                   =\overline W_b(t) W_b(t).
$$
第二式因 $G_t$ 与 $J$ 交换。$B_b(t)$ 是两个截面模共轭的乘积在固定楔坐标下的读数。它保持真空并将 $\mathcal M$ 共轭至其中。尤其 $B_b(t)E_W\subset E_W$。由[模带中点](path.md#代数包含与收缩分解)，对 $x\in E_W$ 有
$$
   \Delta_W^{1/4} B_b(t)x
       =K_b(t)\Delta_W^{1/4}x,\qquad
         K_b(t)=F_b^0(t)^* F_b^0(t),\qquad 0\le K_b(t)\le1.
                                                                    \tag{1}
$$

## 一枚磁向量的条件

令 $a>0$。只取 $t,n$ 为正整数，定义
$$
       E_a=\bigcap_{\substack{u\ge0,\ b>0,\ t,n\ge1\\
                                   u+2nb\tau_t\le a}}
               e^{iuH_0}B_b(t)^n E_W,\qquad
       \mathcal L_a=\overline{E_a+iE_a}.
$$
若 $\mathcal L_a$ 包含一枚[右楔内的非负磁窗](../weakform/probe.md#物理测试) $\xi=\phi(f)\Omega$，便得全阶磁共形。可以更一般地取质量分解中在正测度的 $p,k$ 纤维上为纯第一磁分量、属于质量形式域且其磁迹非零的向量。未从 W 证出这个交的大小。

该交只用一份物理平移及一份固定参数内移的重复，无须在一次乘积里混用不同 $t,b$。若[交代数循环](path.md#结论)，则 $E_a$ 包含其真空实空间，因不足总长度的部分可以在右端追加平移。这也直接给该文的共形结论。

## 从重复次数读取一次损耗

写
$$
       \mathcal B=\left\{v\in\operatorname{Dom}\sqrt{H_0}:
           \sum_{t=1}^\infty e^{-(1-2d)t}D_t^0[v]<\infty\right\},
       \qquad d=\Delta-1/2 .
$$
其中 $D_t^0[v]$ 是[物理正向终点 (4)](../weakform/probe.md#横向自由因子)。取 $x\in E_a$，置 $v=\Delta_W^{1/4}x$。由 $E_W$ 上 $\|\Delta_W^{1/2}x\|=\|x\|$，
$\|\Delta_W^{1/4}x\|\le\|x\|$。给定 $0\le u<a$，$t,n\ge1$，取
$b=(a-u)/(2n\tau_t)$。由 (1) 及平移的模带中点，
$$
       v=e^{-uH_0} K_b(t)^n y,\qquad
                   \|y\|\le\|x\|.
$$
这里 $x=e^{iuH_0}B_b(t)^n x'$ 且 $x'\in E_W$，所以 $y=\Delta_W^{1/4}x'$ 有所述上界。因此 $v_u=e^{uH_0}v$ 存在，且谱演算给
$$
      \|(1-K_b(t))^{1/2}v_u\|^2
           \le\sup_{0\le z\le1}(1-z)z^{2n}\|x\|^2
           \le\frac{\|x\|^2}{2n+1}.
$$
除以 $2b$，送 $n\to\infty$，得
$$
             D_t^0[v_u]\le\frac{\tau_t}{2(a-u)}\|x\|^2 .
                                                                    \tag{2}
$$
存在性和可沿该列由[端点单调公式](../weakform/outward.md#端点与实时间积分)保证。$v_u$ 在 $H_0$ 的形式域，因为 $u$ 还能增大。因此 $v_u\in\mathcal B$，只用 $1-2d>0$。

## 从原空间闭包进入能量图闭包

以 $\mathcal C$ 表 $\mathcal B$ 在 $H_0$ 形式图中的闭包。$z\mapsto e^{zH_0}v$ 在 $\Re z<a$ 为图范数值全纯函数，且由 (2) 在 $0<u<a$ 取值于 $\mathcal C$。故所有 $z$ 均在其中，特别 $e^{-sH_0}v\in\mathcal C$ 对 $s>0$ 成立。

由于 $V_r E_a=E_{e^r a}\subset E_a$ 于 $r\ge0$，上面的 $v$ 也可换成
$\Delta_W^{1/4}V_r x=V_r v$。在 $|\Im r|<\pi/2$，$V_r v$ 是原空间值全纯函数，边界连续，因为 $x\in E_W$。固定 $s>0$，$e^{-sH_0}$ 有界地送原空间至形式图。故 $e^{-sH_0}V_r v$ 在整条带及其边界都取值于 $\mathcal C$。在 $r=-i\pi/2$ 即得
$e^{-sH_0}x\in\mathcal C$。以复线性和原范数极限得到
$$
             e^{-sH_0}\mathcal L_a\subset\mathcal C
                                      \qquad(s>0).                  \tag{3}
$$
对所选 $\xi\in\mathcal L_a$，若 $\xi$ 在形式域，直接令 $s\downarrow0$。否则只用给定的正测度纤维，在 $s\downarrow0$ 的可数列上逐纤维取极限。这是因为 $\mathcal B$ 中每枚向量由物理纤维分解在几乎每个 $p,k$ 上满足[单磁输入的可和性](../weakform/trace.md#结论)，而任一 $\mathcal C$ 中的向量由图逼近和子列选取几乎处处落在该处的质量形式图闭包。对 (3) 的计数列同时使用，再在 $\xi$ 已有质量形式域的各纤维上放开热步。于是其中有一个纯磁输入且迹非零，按该文得证。

## 稀疏的重复次数

上面定义 $E_a$ 时，关于 $n$ 的所有要求均可只取同一无穷子列 $n_j\to\infty$，因 (2) 只用这列。若改为允许所有 $n$，还可在长时间只取任一公差的等距列 $t=m t_0$，$t_0>0$ 固定。由 $D_t^0$ 随 $t$ 不减可覆盖其余整数时刻，故 (2) 同样给出可和性。
