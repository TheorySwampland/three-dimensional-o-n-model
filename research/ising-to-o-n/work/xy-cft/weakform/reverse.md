# 整锥辛补给半径平方上的反向支撑

**研究推导，待复核。** 取[终端模共轭](terminal.md)及[整锥模偏移](offset.md)的三维自由 XY、W、$s,j,B_\infty$。用 $J_W$ 表右楔模共轭，$j$ 已在非标准部分延零。$d=\Delta-1/2\in(0,1/4)$。在[两对 Weyl 坐标](../atlas/causal.md#三种半径)中，
$$
   H_0=(k^2+\mathsf M^2)/(4p),\qquad Q_0=p(Y^2+R^2),\quad
      Y=-i\partial_k,\quad R=\widehat R,\qquad
          J_W \xi(p,k)=j_0\xi(p,-k).
$$
$j_0$ 是质量重数空间 $\mathcal K$ 的共轭。记 $I$ 为第一实磁分量的一次质量嵌入，$\iota$ 为保留 $p,k$ 槽的相应嵌入。记 $J=I\mathcal H_{2d}$ 为[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标)后的嵌入，输入径向变量 $r$，$q=r^2$，测度为 $r^{2d-1}dr=q^{d-1}dq/2$。

## 结论

对每个 $\theta\in\mathbb R$，由下式定义质量重数间的 $I_\theta$，
$$
       \big(e^{i\theta B_\infty}j J_W\iota\,\xi\big)(p,k)
                          =e^{-i\pi\Delta} I_\theta \xi(p,-k).
                                                                    \tag{1}
$$
写
$$
     T_\theta=I_\theta\mathcal H_{2d}=A_\theta+i C_\theta,
   \quad \bar T_\theta f=j_0 T_\theta\bar f,\quad
   A_\theta=(T_\theta+\bar T_\theta)/2,\quad
   C_\theta=(T_\theta-\bar T_\theta)/(2i).
$$
$A_\theta,C_\theta$ 都保持实结构。取半径平方变量 $q$ 上的算子
$$
         (\mathcal L f)(q)=\frac1\pi\,\mathrm{pv}
                        \int_0^\infty\frac{f(t)}{q-t}\,dt .
$$
它是整线 Hilbert 变换在半轴上的压缩，在上述加权空间有界。则对一切 $M\ge0$ 有
$$
 \boxed{\qquad
     \mathbf1_{R^2\le M}(A_\theta+C_\theta\mathcal L)
                                  \mathbf1_{q>M}=0 .
       \qquad}                                                       \tag{2}
$$
这与真实一次的[正向半径谱序](../atlas/causal.md#三种半径)
$\mathbf1_{R^2>M}J\mathbf1_{q\le M}=0$ 相反。即使整锥只在一部分空间上标准，(2) 仍然成立。若 $T_\theta$ 为实，就直接得到它自身的反向支撑。没有据此将实际的 $T_\theta$ 认作实算子。

## 模共轭的坐标及辛补

$s$ 约化所有平移，$j$ 在标准部分保持各平移动量的谱，见[整锥的 Borchers 关系](../atlas/detector.md#递增性与退化部)。$j$ 还与保持整锥的推进、零向旋转、全伸缩交换。右楔 $J_W$ 保持 $p,H_0$ 的谱，将 $k$ 反号。在 $p,k$ 表示中，零向旋转按 $k$ 的平移作用，$J_W$ 将参数反号。由此 $j J_W$ 除去 $k$ 反射后与 $p,k$ 及其两组 Weyl 平移都交换。$B_\infty$ 也与这些群交换。故有 (1)，$I_\theta$ 交织质量和物理伸缩。前方的相位是定义的一部分。

若 $\xi$ 是未来锥内第一实磁窗的真空向量，$J_W\iota\,\xi$ 属于外整过去锥的标准实空间加退化部。因为楔反射把 $(u,v,y)$ 变成 $(-u,-v,y)$，过去锥的实磁窗都在此实空间内。$j$ 把它送入辛补，即对整锥实空间的虚内积为零。$e^{i\theta B_\infty}$ 在标准部分保持辛补，因为物理伸缩和锥模群各自保持它。特别 (1) 左侧在每个有限截锥的辛补中。用 $A_1^*=e^{iQ_0}e^{iH_0}$ 搬回，即属于反楔标准实空间，此处 $A_1$ 指[截锥酉](terminal.md)，下文直接写出其两个因子。

## 未来磁窗贴到光面

在第一实磁分量上取 $(u,v,y)$ 处的点，$u,v>0,\ uv>y^2$，始终先在该开区中作实光滑涂抹。一次谱为
$$
      \exp\left(iu\frac{k^2+m^2}{4p}+ivp+iky\right)
$$
乘固定正归一常数。代 (1) 并施 $e^{iQ_0}e^{iH_0}$。用 $k$ 的 Fourier 和 $m$ 的 Hankel 变换，得到 $p>0$ 的表达式
$$
  c_d (1+u)^{-\Delta}(-ip)^\Delta
      e^{ip(v+Y^2-(Y+y)^2/(1+u))}
         e^{ipR^2} T_\theta\big(e^{-ip q/(1+u)}\big).              \tag{3}
$$
$c_d>0$，$(-ip)^\Delta$ 用右半平面支。确实横向积分给 $e^{i\pi/4}p^{1/2}$，径向给 $e^{i\pi d/2}p^d$，与 (1) 的相位相乘即为 $e^{-i\pi\Delta/2}p^\Delta$。最后一项按涂抹理解。可在 $e^{i(1+u)(k^2+m^2)/(4p)}$ 中先给 $1+u$ 加小正虚部，由[高斯的 Hankel 公式](../atlas/causal.md#标量的一次坐标)取得 (3)。

固定 $j_0$ 实的 $h\in\mathcal K$，支在 $R^2\le M$。取实 $\ell\in C_c^\infty(-\infty,0)$，$\widehat\ell(p)=\int e^{ipx}\ell(x)dx$，并取实光滑紧支 $k_0(Y)$，积分一。以右楔实向量
$$
              ip\,\widehat\ell(p)\,k_0(Y)e^{-ip(M-R^2)}h
$$
测试 (3)。它是右楔实向量，由[半轴实空间](../coboundary/real.md#实楔形)或负支撑波包直接可得，谱点上的附加平移量为 $-(M-R^2)\le0$。由辛补虚配对为零且测度为 $dp\,dY/p$，提取 $ip$ 后取实部。将未来窗趋于 $u=0,\ y=0,\ v=v_0>0$，横向相位正好相消，得到
$$
     \Re\int_0^\infty
       \overline{\widehat\ell(p)}\,e^{ip(M+v_0)}
                  (-ip)^\Delta\,
             \langle h,T_\theta(e^{-ip q})\rangle\,dp=0.            \tag{4}
$$

说明这一极限的合法性。上面的配对中，$e^{ipR^2}$ 与测试的相位合为 $e^{ipM}$。可先在加小热隙的公式把 $p$ 积分移进 $T_\theta$，再与 $h$ 配对。此步在有热隙时是 Hilbert 值绝对可积，因径向衰减使范数在 $p$ 近零至多多一因子 $C_\epsilon p^{-d/2}$。在撤热隙和趋于未来边界时，内积分给出 $q$ 函数。它在 $q$ 有界时一致有界，在无穷端为 $O((1+q)^{-1})$。后一项把 $e^{-ip q/(1+u+i\epsilon)}$ 对 $p$ 积分分部一次，其模至多一，剩下振幅的导数因 $\Delta>0$ 在零端可积，$Y,u,v,y$ 在固定紧段。所得界平方可积于 $q^{d-1}dq$，所以能在径向 Hilbert 范数中取极限。这里仅测试逼近的向量，没有给单点在全空间定义范数。

## 去掉分数次因子

把 $\langle h,T_\theta f\rangle$ 的密度相对 $dq$ 记为 $a(q)+i c(q)$，$a,c$ 实，在负轴延零。二者在 $(0,1)$ 可积，在 $(1,\infty)$ 平方可积，因 $q^{d-1}$ 在后段有界。用 Fourier 约定 $\widehat a(p)=\int e^{-ipq}a(q)dq$，定义
$$
                   F(p)=\widehat a(p)+i\,\mathrm{sgn}(p)\widehat c(p).
$$
它属 $L^\infty+L^2$，在 $p>0$ 正是 (4) 末项，在负侧按实结构延拓。因 $\ell$ 和 $v_0>0$ 任意，(4) 说明 $(-ip)^\Delta F(p)$ 的逆 Fourier 分布支在 $(-\infty,M]$。事实上测试变量是 $M+v_0-x$，$x<0$。

对 $\epsilon>0$ 乘 $(\epsilon-ip)^{-\Delta}$ 仍有同一支撑，因为该乘子的逆 Fourier 变换是
$\mathbf1_{q<0}|q|^{\Delta-1}e^{\epsilon q}/\Gamma(\Delta)$。可在测试上先作卷积或截断此核的远尾。让 $\epsilon\downarrow0$，相乘的两个分数次因子的积模不超过一且几乎处处趋一。由 $F\in L^\infty+L^2$ 即得 $F$ 的逆变换仍支在 $(-\infty,M]$，没有零频多项式。也就是
$$
                       a-\mathcal H_{\mathbb R}c=0
                                      \quad\text{在 }(M,\infty),
$$
其中 $\mathcal H_{\mathbb R}$ 的 Fourier 乘子为 $-i\,\mathrm{sgn}(p)$。与 $\varphi\in C_c^\infty(M,\infty)$ 配对，移过反对称核，得到 $\langle h,(A_\theta+C_\theta\mathcal L)\varphi\rangle=0$。实 $h$ 的复线性包给整个相应谱段，这就得到 (2) 的稠密测试版本。

## 对数半径表示

置 $x=\log r$，输入 $f(q)$ 换作 $e^{dx}f(e^{2x})$。$\mathcal L$ 在 $x$ 的 Fourier 变量 $\tau$ 上乘
$$
              k(\tau)=\cot\!\left(\frac{\pi(-d+i\tau)}2\right).
                                                                    \tag{5}
$$
确实作用在 $q^{(-d+i\tau)/2}$ 时，换元 $t=qz$，用
$\pi^{-1}\mathrm{pv}\int_0^\infty z^{a-1}(1-z)^{-1}dz=\cot(\pi a)$，
$a=1+(-d+i\tau)/2$。该式先按 $z=1$ 对称去邻域，从 $(1,\infty)$ 换元到 $(0,1)$，展开几何级数与余切部分分式比较即可。换回 $x$ 是光滑截断后按主值分布极限，核在两端指数衰减，故 Fourier 表示合法。乘子有界，证明 $\mathcal L$ 有界及 (2) 全域成立。

特别 $\mathcal T_\theta=A_\theta+C_\theta\mathcal L$ 的值没有零半径分量，且在正半径对数坐标中为有界平移乘子，其 Fourier 符号有下半平面有界全纯延拓。确实其支撑不向左移动，由[单向卷积的证明](../atlas/causal.md#有方向的嵌入)反号得到。注意 $\mathcal T_\theta$ 不一定交织质量，不能把 (5) 当成常数因子。
