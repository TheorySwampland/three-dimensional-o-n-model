# 真首达以后，半空间入口何时不留面质量

**研究推导，待复核。** 把[首次泊松观测](../nullcone/landing.md)从内球移到整个半空间，保留真实前缀的联合律。当 Yukawa 谱总质量无穷时，全部入口都在开半空间。证明只用势核和正测度，允许非幂律的混合以及常数死亡率。

## 真前缀和首次观测

采用[真前缀预解式](../nullcone/entrance.md)的三维最近邻零场单位球面模型、固定有限 $N\ge3$、偶周期磁化率端点和该温度的周期极限态，W 和宽二荷纪录的共同子列。用体积磁窗及 $R^3 b_R$ 单位的实际时间。记
$$
 H=\{x_1>0\},\quad S=\partial H,\quad \theta(x_1,x')=(-x_1,x'),
 \qquad p_h=G*h .
$$
从非负非零光滑紧支起窗 $w$ 出发，支撑在 $x_1<0$。到首次进入格点面时停在入步，不读本次停留。偶周期盒还在周期对面作同样的停止，两个面合起来分隔两侧。用 $\omega_R$ 记此前全部报告的任意可测函数，值在固定紧度量空间 $\Omega$，允许随格距变化，不用实际终点。记
$$
 M_{A,R}(h)=\int A(\omega_R)\,d\mu_{w,h}.
$$
$A\in C(\Omega)$，终窗 $h$ 光滑紧支在 $H$。先热力学后格距，可再抽使这些量同时收敛到 $M_A(h)$，由可数稠密、紧集上的质量界和对角法即可。记 $P(A)=M_A(\theta w)$，保留未归一质量。

有唯一一份正测度 $\Pi$ 于 $\Omega\times\overline H$ 满足
$$
 \boxed{\quad M_A(h)=\int A(\omega)p_h(z)\,d\Pi(\omega,z),\qquad
       \Pi(\Omega,dz)=\eta_*(dz).\quad}                              \tag{1}
$$
这里 $\eta_*$ 是[参考过程](../polar/jordan.md#参考段及相互奇异)从 $w(x)\,dx$ 出发，死亡以前首次进入开半空间的分布，取时刻下确界处的右连续位置，暂许在 $S$ 上。$\Pi(d\omega,dz)p_{\theta w}(z)$ 的第一边缘就是 $P$。对 $u\ge0$ 光滑紧支于 $H$，还可把左边的原路径加权 $e^{-L(u)}$，右边的 $p_h$ 对应改为 $G_u h$。

取 $0\le v_n\uparrow\mathbf1_H$，光滑且紧支于 $H$，在每个内紧集最终等于一。按速率 $n v_n$ 在实际路的定标时间上取第一次泊松观测，成功记为 $E_n$，成功位置为 $Z_n$。则对 $g\ge0$ 非零光滑紧支体窗和连续紧支 $F$，
$$
       \lim_{n\to\infty}\lim_R
       \int A(\omega_R)\mathbf1_{E_n}
                       \frac{F(Z_n)}{p_g(Z_n)}\,d\mu_{w,g}
                   =\int A(\omega)F(z)\,d\Pi(\omega,z).             \tag{2}
$$
这里 $F$ 可在真面不为零。格点上真入步在分隔面上，不把它等同于 $Z_n$。

## 从预解式读出联合律

固定 $n$，由[按颜色分段 (5)](../nullcone/entrance.md#按颜色分段)，左边的内极限等于
$$
              \alpha n M_A\big(B_{n v_n}(v_n F)\big),
    \qquad B_v h=h-\alpha vG_v h.
$$
可先用光滑测试再一致逼近。$A=1$ 时这是参考过程的首次观测位置，有无观测按死亡时刻判断。确实从观测位置以后，用强 Markov 性把终窗及终止时间积掉，正给 $p_g$。这些 $z$ 边缘随 $n$ 弱收敛到 $\eta_*$，因为共用同一指数阈值时观测时间降到进入时刻，过程右连续。在进入时刻后任意短的一段内，只要有开侧位置，就有一段正长度的时间在某内紧集内。故全体联合律紧。

给 $h$ 及 $u$ 取 $v_n$ 最终等于一的紧集。未观测到的桥质量由[指数律 (4)](../nullcone/entrance.md#指数律)至多为 $O_h(1/n)$，这里取 $|h|$ 的光滑非负紧支包络作端窗，用 $v_n\ge c |h|/p_{|h|}$ 的包络版本。成功时 $L(u)$ 在首次观测以前至多为所用的指数阈值乘 $\|u\|_\infty/n$。因此[观测处的后段 (2)](../nullcone/landing.md#观测处的后段)的同一分段计算给出 (1) 及其加势式。$G_u h$ 连续有界，因为 $G_u h=G(h-\alpha uG_u h)$ 且 $|G_u h|\le p_{|h|}$。

为证唯一，记 $\eta_A(dz)=\int A(\omega)\Pi(d\omega,dz)$。由强 Markov 性，$G\eta_*\le p_w$ 几乎处处，且在 $H$ 内几乎处处取等。前一个不等式由下半连续逐点成立。于是 $\eta_*$ 具有有限 $G$ 能量。每个绝对值受 $C\eta_*$ 支配的测度均属于 $C_c^\infty(H)$ 的能量闭包，先截到大紧集，再沿 $e_1$ 向内平移，最后用小支撑卷积。前一步用有限绝对能量，后两步用 Fourier 表示和支配收敛，能量表示见[球内的唯一性](../nullcone/landing.md#称量首次进入球时的位置)。因而两份候选的 $\eta_A$ 之差在此闭包中且与它正交，能量为零。由 $\widehat G>0$ 得到唯一性。这也证明 (2) 不再依赖额外聚点。

## 去掉面上的部分

写
$$
 \alpha\widehat G(\xi)=\int_{[0,\infty)}
              \frac{\sigma(ds)}{|\xi|^2+s}
               =\frac1{\psi(|\xi|^2)},\quad
 \psi(\lambda)=\kappa+b\lambda+
                 \int_{(0,\infty)}\frac{\lambda}{\lambda+s}\,\rho(ds),
         \qquad \Phi(r)=\psi(r^{-2})^{-1}.
$$
由[逆核表示](../polar/jordan.md#参考段及相互奇异)，$\psi(\infty)=\infty$。这里 $\rho$ 表逆核的测度。由 $\psi(\lambda)/\lambda$ 在无穷远的极限，$b=0$ 当且仅当 $\sigma$ 总质量无穷。此时
$$
                  \boxed{\quad \eta_*(S)=0 .\quad}                  \tag{3}
$$

令 $D=G(w-\eta_*)$，则 $D\ge0$ 有界，在 $H$ 内几乎处处为零，且 $\alpha\psi(-\Delta)D=w-\eta_*$。末式按能量与全空间光滑紧支测试的配对读即可。令
$$
        K_s(x)=\frac{s e^{-\sqrt s|x|}}{4\pi|x|},\qquad
   \psi(-\Delta)\varphi=\kappa\varphi+
                    \int(\varphi-K_s*\varphi)\rho(ds) .
$$
在 $b=0$ 下此式在 $L^1$ 成立，因积分中的范数由 $C_\varphi\min(1,1/s)$ 控制，取 $K_s$ 的二阶矩即可。先截断 $\rho$，由 Fourier 能量表示传到所述配对，亦可用 $D$ 的有界性传到 $L^1$ 配对。

在 $H$ 上，$\eta_*$ 的密度因此是 $\alpha\int K_s*D\,\rho(ds)$。把 $H$ 上的质量全部积分，横向积分后的核是 $\sqrt{s}\,e^{-\sqrt{s}|x_1|}/2$，所以
$$
        B(a)=\int_{x_1<0}D(x)e^{-a|x_1|}\,dx,\qquad
        \frac{\alpha}2\int B(\sqrt s)\,\rho(ds)=\eta_*(H)<\infty.    \tag{4}
$$
另一方面，对任意 $s_0>0$ 都有
$$
                      \int_{s>s_0}\frac{\rho(ds)}{\psi(s)}=\infty .
$$
若有限，加大 $s_0$ 使该尾小于 $1/2$。由凹性和单调性，
$\lambda\psi(s)/(\lambda+s)\le\psi(\lambda)$，故
$\psi(\lambda)\le \kappa+\rho((0,s_0])+\psi(\lambda)/2$，与无界矛盾。结合 (4)，存在 $s_j\to\infty$ 使 $\psi(s_j)B(\sqrt{s_j})\to0$。

取 $0\le\varphi_r(x)=\chi(x_1/r)f(x')\le1$ 光滑紧支，$\chi$ 支在 $[-1,1]$ 且 $\chi(0)=1$。小 $r$ 时它避开 $w$。由上面的算子公式，
$$
  \alpha^{-1}\eta_*(\varphi_r)
        \le\int D(x)\int (K_s*\varphi_r-\varphi_r)_+(x)\rho(ds)\,dx.
$$
在 $-2r\le x_1<0$，内层积分由二阶 Taylor 界至多
$C\int\min(1,1/(sr^2))\rho(ds)\le C'\psi(r^{-2})$。在 $x_1<-2r$，由横向积分，
$$
    K_s*\varphi_r(x)
     \le e^{-\sqrt{s}|x_1|}\sinh(\sqrt{s}r)
     \le
     \begin{cases}
        C\sqrt{s}r\,e^{-\sqrt{s}|x_1|}, & sr^2\le1,\\
        C(sr^2)^{-1}e^{-|x_1|/(4r)}, & sr^2>1.
     \end{cases}
$$
第一项由 (4) 及支配收敛为 $o(1)$。第二项和近面部分合计至多
$C\psi(r^{-2})B(1/(4r))$。取 $r_j=1/(4\sqrt{s_j})$，用 $\psi(16s_j)\le16\psi(s_j)$ 即趋零。让 $f$ 覆盖任意紧片得 (3)。

这里没有对真首达与下一处定标可见位置的距离作小量假定。若谱总质量有限，$b>0$，测试中多出局部二阶项，上述去面证明不适用。
