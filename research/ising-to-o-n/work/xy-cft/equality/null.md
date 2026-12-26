# 单个零平面弧旁的高度检验

**条件定理，研究推导待复核。** 只在一份固定光滑参考剖面附近作一侧小高度估计，便可代替[整个小斜率族上的有界性](separate.md)或[全部有界曲率剖面上的高度 Lipschitz 条件](packing.md)。参考弧同时处在光锥和一个零平面上。这里不需要任意剖面的形状导数、相触时的次模性或连续性。

## 假设与结论

写 $y=\log\ell$，$\ell$ 为半径倒数的一半。取 $0<\kappa<1/10$，对所有 $\|y'\|_\infty<\kappa$ 的实光滑剖面有实读数 $F(y)$。只保留以下对称及次序。

* 常数平移、旋转及[域内小 Lorentz 推进](oscillation.md#假设和结论)不改变 $F$。
* 记 $J(y;p)=F(y+p)-F(y)$。非负光滑 $a,b$ 支撑相距正量、四份读数合法时，
  $$
                      D(y;a,b)=J(y;a)-J(y+b;a)\ge0.                \tag{1}
  $$

取充分小的固定 $\gamma>0$，只依赖 $\kappa$。在 $[-\pi,\pi]$ 上选 $[0,1]$ 值光滑 $\chi$，在 $|\varphi|\le2\gamma$ 上为一，$|\varphi|\ge3\gamma$ 时为零，$\|\chi'\|_\infty\le 4/\gamma$。置
$$
               \psi(\varphi)=\chi(\varphi)\log\cos^2(\varphi/2)
$$
并在截断外取零。中央弧对应半径 $1/(1+\cos\varphi)$，在以原点为尖的未来光锥上正是 $t+x_1=1$ 的一段。

对 $s\downarrow0$ 定义
$$
              \|u\|_{(s)}=\|u\|_\infty+s\|u'\|_\infty+
                                             s^2\|u''\|_\infty .
$$
只加一项假设。对每个固定 $M<\infty$，
$$
 \boxed{\qquad
          J(\psi+v;p)\ \ge\ -o_M(s)
 \quad
 \begin{gathered}
       p\ge0,\quad \operatorname{supp}p\subset[-\gamma,\gamma],\\
       \operatorname{supp}v\subset[-3\gamma,3\gamma],\\
       \|v\|_{(s)}+\|p\|_{(s)}\le M s^2 .
 \end{gathered} \qquad}                                             \tag{2}
$$
小量对所列光滑变化一致。特别地，只在 $\psi$ 处有关于高度的一致 $o(\sqrt{\text{高度}})$ 连续模，允许固定二阶导数上界，也足以推出 (2)。一般的 $O(s)$ 在以下求和时还不够。

**结论。** 存在 $\eta>0$，当 $y,a,b$ 的斜率分别至多 $\eta$ 时，(1) 必为等式：
$$
                              D(y;a,b)=0 .                         \tag{3}
$$
仍须把读数同实际四模误差比较，且未从原格证明 (2)。

## 把高频光滑化的代价送到参考弧

先证明如下传递。取两组光滑剖面 $f_s,\tilde f_s$，斜率至多 $\eta_0$，$\eta_0$ 只需依赖 $\kappa,\gamma$ 充分小。设有共同光滑参考 $q_s$，其斜率也至多 $\eta_0$，且
$$
   \|q_s''\|_\infty\le M,\quad
   \|f_s-q_s\|_\infty+\|\tilde f_s-q_s\|_\infty\le M s^2,\quad
   \|f_s''\|_\infty+\|\tilde f_s''\|_\infty\le M s^{-2}.
$$
则一致有
$$
                         F(\tilde f_s)-F(f_s)=o_M(1).                \tag{4}
$$

令 $p=\tilde f_s-f_s+2Ms^2\ge0$。取平滑非负单位分解，把圆分到 $O_\gamma(1/s)$ 个半宽至多 $\gamma s/20$ 的区间，每点只遇到有界份，前两阶导数上界为 $O_\gamma(s^{-1}),O_\gamma(s^{-2})$。依次添加 $p$ 乘各份权重。在每步的当前背景 $y$ 上，与 $q_s$ 的一致差仍为 $O_M(s^2)$，二阶导数仍为 $O_{M,\gamma}(s^{-2})$，斜率至多 $4\eta_0+O_{M,\gamma}(s)$。所加的一份 $a$ 也有
$$
 \|a\|_\infty=O_M(s^2),\qquad
 \|a'\|_\infty\le2\eta_0+O_{M,\gamma}(s),\qquad
 \|a''\|_\infty=O_{M,\gamma}(s^{-2}).
$$
只须证明每步的 $J(y;a)$ 至少为 $-o_M(s)$，再反向走一次即可。下文固定 $\kappa,\gamma$，小量的下标中不再列出它们。

### 先消去共同参考的切线

旋转使区间中心为零。用一份固定于该步的小推进 $g$ 使 $q_s^g$ 在零点导数为零。
例如
$$
       \tan\frac{g(\theta)}2=
               \frac{\tan(\theta/2)}{1+q_s'(0)\tan(\theta/2)} .
$$
它固定零点且 $g'(0)=1$。所有参数取在恒等附近，变换前后的角区间长度至多相差二倍。再平移常数使背景在零点为零。仍记为 $y,a$，则原有大小与斜率估计只改绝对常数。又因共同参考的二阶导数有固定界，在中央区有
$$
                       \sup_{|\theta|\le10\gamma s}
                                      |y(\theta)|=O_M(s^2).         \tag{5}
$$
这里不能只从 $y$ 的斜率界推断 (5)。

### 再放大一个短弧

令
$$
    B=s^{-2},\qquad m_t=1+t B(1-\cos\theta),\qquad
    h_t(0)=0,\qquad h_t'=\sqrt{1+2tB}/m_t,\qquad h=h_1 .
$$
这是[放平一份仿射圆的坐标](smooth.md#重合区间与参考系)。写 $l=e^y$，取
$$
    V=m_1\exp\!\left(\chi(h\theta)\log(l/m_1)\right),\qquad
    L_t=(1-t)l+tV .
$$
用 $h\theta$ 表示 $h(\theta)$。在 $|h\theta|\ge2\gamma$ 处 $|\theta|$ 至少是 $\gamma s$ 的固定倍数。由 $1-\cos\theta\ge2\theta^2/\pi^2$ 和 $|l-1|\le C\eta_0|\theta|$，此处 $m_1\ge l$。故 $V\ge l$，且在 $a$ 支撑的邻域相等。

确认比较所用的中间参考系都合法。在 $|h\theta|\le3\gamma$ 上 $|\theta|\le10\gamma s$，$m_1-1=O(\gamma^2)$，$|m_1'|=O(\gamma/s)$，由 (5) 得
$$
                   |V-m_1|\le C\gamma^2,\qquad
                   |(V-m_1)'|\le C\gamma/s+C\eta_0
$$
对充分小 $s$ 成立。于是在
$L_t-m_t=(1-t)(l-1)+t(V-m_1)$
上使用[剩余项的斜率界 (6)](smooth.md#重合区间与参考系)，有
$$
      \|((\log L_t)^{h_t})'\|_\infty
              \le C(\eta_0+\gamma)
$$
且 $C$ 为绝对常数。变换后的改动 $a\circ h_t^{-1}$ 只在 $|\theta|<\gamma s$ 的像内有值，其斜率至多为原斜率的两倍。先取小 $\gamma$ 再取小 $\eta_0$，就可在每一步用有裕量的推进。对每份固定 $s$ 取充分细的有限剖分，按[有序比较 (4)](packing.md#条件和结论)得
$$
       J(y;a)\ \ge\ J(z;p_*),\qquad
       z=\chi\,[(y-\log m_1)\circ h^{-1}],\quad p_*=a\circ h^{-1}.      \tag{6}
$$
右侧的 $z$ 与实际变换后的背景只差常数。

令 $\varphi=h(\theta)$。由 $\tan(\varphi/2)=\sqrt{1+2B}\tan(\theta/2)$ 得
$$
 -\log m_1(h^{-1}\varphi)
    =\log\left(\cos^2(\varphi/2)+(1+2B)^{-1}\sin^2(\varphi/2)\right).
$$
在 $|\varphi|\le3\gamma$ 上，此式与 $\log\cos^2(\varphi/2)$ 的二阶范数差为 $O(s^2)$。在同一区间 $h^{-1}$ 的前两阶导数均为 $O(s)$。于是 (5)、原有的一二阶界给
$$
               \|z-\psi\|_{(s)}+\|p_*\|_{(s)}
                            \le C_{M,\gamma}s^2 .
$$
两份支撑分别在所需区间内，故 (6) 的右侧由 (2) 至少为 $-o_M(s)$。这证明 (4)。

## 一次有限排序

固定小的 $\sigma>0$，取 $0<r\le\sigma$，对
$$
            y_j(\theta)=\log(1+r\cos(\theta-\theta_*-2\pi j/N))
$$
用[交线平段化 (3)](separate.md#把每个交线变成平段)，这次取 $\tau=10^{-5}/N$。即在各个 $\theta_q=\theta_*+\pi q/N$ 的 $\tau$ 邻域，用同一缩放截断权在中央半宽部分替换成 $y_j(\theta_q)-4\sigma\tau$。由 (4)，每份修改后的读数为 $F(0)+o(1)$。确实令 $s=N^{-1/2}$，原 $y_j$ 是共同参考，改动一致为 $O(1/N)$，斜率至多 $C\sigma$，二阶导数为 $O(N)$。每个原仿射圆由常数小推进而来。

全部逐角排序只用 (1)，因为交点都已放入共同平段。每个最终秩剖面有周期 $2\pi/N$，仍有同样的斜率及二阶导数上界，故其振幅为 $O(1/N)$。这次以常数为参考用 (4)，最终各读数也都是 $F(0)+o(1)$。两处小量均可对下标一致。因此对一对角差为固定有理周角的圆，当 $N$ 取分母的倍数时，可先同时比较与 $N$ 成正比的互相旋转的各对，再完成排序。每对的非负差额趋零。

最后完全按[两半圆夹逼](separate.md#让两个半圆的比较支配指定实验)取一对这样的圆，选 $\eta$ 为 $\sigma$ 的充分小倍数。在其余网格点处，原有余量至少为 $c\sigma(\pi/N-\tau)$，远大于改动的 $O(\sigma\tau)$，因而夹逼仍成立。两分界点处对目标背景 $y$ 作相同替换。九份非负项的比较仍只用正间隔。把背景修改去掉时，用 (4) 分别对原来的四份光滑剖面比较，每项误差为 $o(1)$。即得两半圆取等，再用有限分割得到一般情形的 (3)。

本页将读数的未知局部界集中在一条零平面上的固定参考弧。式 (2) 的小改动仍沿原光锥发生，一般会离开这张零平面。不能把它当作在同一零平面内移动直线的已有结论。由 (3) 接到[一次磁模上界](angle.md)，仍须有对实际四模误差的控制。
