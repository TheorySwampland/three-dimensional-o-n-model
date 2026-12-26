# 低频与真实稀疏观测共同出现时的整层预测

**条件定理，研究推导待复核。** 在[协方差椭球](ellipsoid.md)的三维临界自由 XY、柱曲率条件和单层或双层信号 $Z=uX_0+vX_1$ 下，取[有隙整层预测](label.md) $R=R(X_0)$，$|F|\le1$。给定 $0<\omega<1$，存在 $\eta>0$ 使下列结论成立。$A$ 为行正交归一的实矩阵，秩 $d\le L^\eta$，支在直径 $C L$ 的片。写
$$
          T=A Z,\qquad V=I+\operatorname{Cov} T,\qquad
                    A=C B+D ,
$$
满足

* $B$ 至多 $d$ 行，行正交归一，$\|C\|\le C_0$ 且
$\|V^{-1/2} C\|\le L^{-\omega}$；
* $D$ 只用至多 $m=\lceil L^\eta\rceil$ 个半径 $m$ 的任意格盒。不要求这些盒彼此分离，也不要求它们与 $B$ 的支撑分离。

若 $N$ 为独立标准高斯，存在可测 $g$ 使
$$
                       E|R-g(T+N)|^2\le L^{-1+\eta},
$$
则 $\operatorname{Var} R\to0$。特别允许取 $uv=\beta_\chi$ 的[真实高斯辅助缝](gaussian.md)。第一项可取 $A$ 的切向低频部分，例如用频率 $|p|\le L^{-\rho}$ 的乘子时按[低频权 (2)](coherent.md#分出切向低频)可取 $\omega<\rho/4$。本页另要求余项的空间支撑稀疏。

## 两个时间尺度

写 $Z_t=u X_t+vX_{t+1}$，$S_t=B Z_t$，$U_t=D Z_t$，$T_t=C S_t+U_t$。若 $B$ 无行可添任意一个单位行并增添 $C$ 的一列零。取 $\delta=\omega/16$、$H=L^\delta$。由[椭球内第一阶估计](coherent.md#分出切向低频)的 (3)，有 $|h|\le1$、$h$ 光滑，使
$$
       E|R(X_t)-h(T_t)|^2+
       \sup_{|V^{-1/2}z|\le H^{-2}} E|\nabla h(T_t+z)|^2
                                     \le C_1 L^{-1+\eta}.           \tag{1}
$$
该式证明只用[平移界](ellipsoid.md#平移界)，对当前双层同样成立。取 $\eta$ 充分小使秩条件成立。

设 $\varepsilon>0$ 为[平行格层差分](../screen/jump.md)的幂，令
$$
         b=\lfloor L^{\omega/4}\rfloor,\quad
         r=\lceil (2m)^{900}\rceil,\quad
         \tau=\sqrt d L^\eta b^{(1-\varepsilon)/2},\qquad
                       M=4d\tau .
$$
缩小 $\eta$ 使 $r=o(b)$、$M^2 L^\eta=o(b)$ 及 $2M L^{-\omega}\le H^{-2}$。除去概率 $O(L^{-4})$ 的事件，有
$$
         |S_t-S_{t-r}|\le\tau,\qquad
                  |S_t-S_b|\le\tau\quad(t=0,b).
$$
这里对每个坐标用平行格层差分的足够高固定阶矩。还可把 $S_{t-r}$ 换成只用 $X_{t-r}$ 的
$$
               Q_t=(u+v) B X_{t-r}
$$
仍有 $|S_t-Q_t|\le\tau$，并有 $|Q_0-Q_b|\le\tau$，同样只用该差分界。写 $P_t=R(X_{t-r})$。由 $R$ 的时间谱有隙表示，
$$
                      E|R(X_t)-P_t|^2\le C r/L.                    \tag{2}
$$

## 共用一份稀疏读数

先按原联合律取 $X_{-r},X_{b-r}$。只在此步要求保留两份较早层之间的真正时间转移。分别考虑给定 $X_{t-r}$ 后的单端 $(S_t,U_t)$ 条件律。由[稀疏盒的整半空间条件律 (1)](broad.md#看到整个远半空间后稀疏盒条件律的偏差尾)，除去概率 $O(e^{-m^2})$ 的较早层配置，两个 $U_t$ 条件律到同一真实边缘的总变差都不超过 $1/(2m)$。这里只条件于各自的较早层。

在这些配置上，用两个 $U_t$ 条件律的公共部分（两个密度之最小者）取一份 $U$，再按各自给定 $U$ 的条件律补上 $S_t$。得到质量至少 $1-1/m$ 的次概率，两个端部 $(X_{t-r},S_t,U)$ 的未归一边缘均由相应真实联合律上盖；对坏的较早层配置取零测度。写 $\mathcal E$ 为所得次概率积分。则
$$
 \begin{aligned}
         E|P_0-P_b|^2
             &\le C e^{-m^2}+ 2\mathcal E |P_0-P_b|^2,\\
         \mathcal E |P_t-h(C S_t+U)|^2
             &\le C(r/L+L^{-1+\eta}).
 \end{aligned}                                                      \tag{3}
$$
第一式使用**每一对**好配置上质量至少一半，$P_0,P_b$ 给定该对后是定值，不损失 $1/m$ 级的加性误差。第二式用真实边缘上盖及 (1)、(2)。由同一上盖，$|S_0-S_b|>3\tau$ 的次概率至多 $O(L^{-4})$。

## 在共同读数上连接两端

在 $|S_0-S_b|\le3\tau$ 时，以两点为中心半径 $M$ 的球有至少固定体积比的公共部分，因 $B(S_0,M-3\tau)$ 已足够。把 $h(C S_t+U)$ 分别连到该公共部分内的同一点，再对该点平均，得到
$$
    |h(C S_0+U)-h(C S_b+U)|^2
      \le C M^2\sum_{t=0,b}\int_0^1
             \fint_{|y|\le M}|\nabla h(C S_t+U+\lambda C y)|^2\,dy\,d\lambda .
$$
上式在 $B$ 的行数维空间积分。由于 $|V^{-1/2}\lambda C y|\le H^{-2}$，对两端分别利用真实边缘上盖和 (1)，再代入 (3)，得
$$
          E|R(X_0)-R(X_b)|^2=E|P_0-P_b|^2
                   \le C(r/L+M^2 L^{-1+\eta}+L^{-4})=o(b/L).
$$
按[有隙预测的远距比较](dimension.md#只用原预测作远距比较)即得结论。
