# 非幂律二点上的复时间试轨道

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的一份非高斯复返磁场，使用[两端严格指数](../../non-gaussianity/recurrence/strict.md)。单分量二点无接触，分离密度在两端为 $r^{-2\Delta+o(1)}$，$1/2<\Delta=(3-p)/2<1$。这里 $\Delta$ 只是两端指数，**没有**假设精确伸缩律。下面构造可用[带上的下界](strip.md)的轨道。为避免对所有空间窗要求同一角均值取列，轨道只改变时间坐标，横向涂抹保持固定。

## 时间轴谱

令 $g$ 为实光滑紧支时间测试，支在 $[-R,R]$，$\rho_\eta$ 为支在 $|y|\le\eta$ 的非负光滑空间概率密度，$\eta=0$ 表示点质量。记
$$
       X_\eta(g)=\int g(u)\rho_\eta(y)\phi^1(u,y)\Omega\,du\,dy .
$$
在时间平移的循环谱坐标中它就是 $\widehat g(E)=\int e^{iuE}g(u)du$，平方范数用 $d\sigma_\eta(E)$ 积分。由空间涂抹的 Fourier 模不超过一，$d\sigma_\eta\le d\sigma_0$。对充分小的任意 $\varepsilon>0$，
$$
 d\sigma_0(E)\le C_\varepsilon
        \big(E^{2\Delta-1-2\varepsilon}
                    +E^{2\Delta-1+2\varepsilon}\big)dE,\quad E>0.       \tag{1}
$$
确实由标量 Källén–Lehmann 表示，固定质量 $m$ 的正频测度是常数乘 $d^2p/\sqrt{|p|^2+m^2}$，推至能量轴是常数乘 $\mathbf1_{E>m}dE$。真空原子由居中和聚簇排除。总轴密度 $w$ 递增，且
$\int e^{-rE}w(E)dE=k(r)$ 为实际欧氏二点，参看[二点谱与轴值](../../non-gaussianity/selection/return.md)。取 $r=1/L$ 并仅积 $[L,2L]$ 得 $w(L)\le C k(1/L)/L$。这给 (1)，也给所有轴上时间光滑化的点向量及能量期望。

## 试轨道

取 $A,B>R$，$c=A/(A+B)$。对 $z=e^\zeta$ 设
$$
 m_z(u)=\frac{(Bz+A)u+AB(z-1)}{(z-1)u+Az+B},
 \quad
 l_z(u)=m_z'(u)=\frac{z}{(C_z+D_z u)^2},
 \quad C_z=1-c+cz,\quad D_z=\frac{z-1}{A+B}.
$$
在 $0<\Im\zeta<\pi$ 内，$m_z$ 把 $(-A,B)$ 送进上半平面。取从实 $\zeta$ 延续的幂，定义
$$
       x_\eta(\zeta)(E)=\int g(u) l_z(u)^\Delta e^{iE m_z(u)}du .       \tag{2}
$$
它在开带中全纯，实轴上是支在 $(-A,B)$ 的实时间测试的真空向量。尤其当 $A=a-\eta,\ B=b-\eta$ 时，对 $a,b>R+\eta$ 该底边曲线属于两尖 $(-a,0),(b,0)$ 的双锥一次实空间。对 $\eta=0$ 可将轴上紧支时间测试先作空间近似，再由 (1) 收敛。

## 上边的极点

以下闭带范数界是使用 (2) 的关键。令
$$
 M_z=|C_z|+|D_z|,\qquad
 0<\varepsilon<\min\{\Delta-1/2,(1-\Delta)/4,1/8\}.
$$
则 $x_\eta$ 连续到闭带，且
$$
 \|x_\eta(\zeta)\|\le C_{g,\varepsilon}
     \left[\left(\frac{|z|}{M_z^2}\right)^\varepsilon
                +\left(\frac{M_z^2}{|z|}\right)^\varepsilon\right].    \tag{3}
$$
右侧常数不依赖 $A,B,\eta$。特别，对固定 $A,B$ 有 $O_{A,B}(e^{\varepsilon|\Re\zeta|})$，包括上边有测试点被送到无穷远的时刻。

**证明。** 按 (1) 分别在 $d=\Delta\pm\varepsilon$ 的纯幂空间 $\mathcal H_d=L^2(\mathbb R_+,E^{2d-1}dE)$ 估计 (2)。令 $V_t^{(d)}$ 是该空间中用 $l_{e^t}^d$ 搬运区间内测试的酉群。实区间一次空间标准且此群由模算子给出。这里可直接沿[双曲时间核的证明](projection.md#一次空间的模流只用二点)取空间坐标为零。说明时间轴情形的两个细节。

* 真实一次向量的复张成稠密来自单边频谱。分离性也可从三维纯幂广义自由场得到。将时间轴向量嵌到同一双锥的全时空一次空间，实轴向量由双锥内空间光滑化逼近，故不能与自己的 $i$ 倍有非零公共向量。
* 时间轴核的同点奇性是分布边值。作 $u\mapsto\log((u+A)/(B-u))$ 换元及权补偿后，核为常数乘 $[-i\,2\sinh((t+i0)/2)]^{-2d}$。它在 $0<\Im t<2\pi$ 解析，上边是共轭边值。对紧支光滑测试作卷积后平移 Fourier 积分路径即可得到同一谱关系。具体在两个端点的唯一有限奇点附近，用 $2d<2$ 将 $(t+i0)^{-2d}$ 写成局部可积幂 $(t+i0)^{1-2d}$ 的一次分布导数乘常数，光滑因子直接乘入。远端指数衰减。其余图核心论证相同。

于是对任何复光滑测试 $v$ 支在该区间内，$V_{t+i\theta}^{(d)}\widehat v$ 在 $0\le\theta\le\pi$ 的范数至多为
$\|\widehat v\|_{\mathcal H_d}+\|\widehat{\bar v}\|_{\mathcal H_d}$。这是因为上边范数等于第二项，带内用谱积分。其频谱表达就是 (2) 将 $g,\Delta$ 换成 $v,d$，可先对紧的能量段由底边值的解析唯一性确认。因此对每个开带点用
$$
                  v(u)=g(u) l_z(u)^{\Delta-d}
$$
即可。两项范数均受全轴 $H^{d-1/2}$ Sobolev 范数控制。

将 $|z|^{\Delta-d} M_z^{-2(\Delta-d)}$ 的大小提走，只需控制 $g(u)(C+D u)^\gamma$，$|C|+|D|=1$，$\gamma=\pm2\varepsilon$。复幂辐角沿上半平面取值。若 $|D|$ 很小则因子远离零。否则写 $u_0=\Re(-C/D)$，在紧支内函数和导数分别受 $C_g(1+|u-u_0|^{-2\varepsilon})$ 和 $C_g(1+|u-u_0|^{-1-2\varepsilon})$ 控制。对 $0<h<1$，在 $|u-u_0|\le2h$ 用函数界，在余处用导数界，得到平移差的平方积分 $\lesssim h^{1-4\varepsilon}$。因 $d-1/2<1/2-2\varepsilon$，足以控制所需 Sobolev 范数，甚至控制稍高的阶。趋近上边时几乎处处有极限，按上述局部可积界的统一可积性得 $L^2$ 收敛，再插值得所需范数收敛。结合 $V^{(d)}$ 在固定测试上的闭带连续性即得 (3) 和连续延拓。两种纯幂空间的延拓逐段在能量坐标上相同，故适用于原轴谱。

## 大双锥的边界极限

记 $x_\eta=x_\eta(0)$，对实 $v$ 设
$$
 N_{\eta,g}(v)
       =e^{2\Delta v}\int|\widehat g(e^v E)|^2d\sigma_\eta(E).
$$
令 $A,B\to\infty$，$c\to c_0\in(0,1)$。对 $z=e^t$ 或 $-e^t$，除 $1-c_0+c_0z=0$ 外，(2) 在相应边上的平方范数趋向
$$
      N_{\eta,g}\!\left(\log\frac{|z|}
                           {(1-c_0+c_0 z)^2}\right).                 \tag{4}
$$
因为可先去掉共同的实平移 $m_z(0)$，其余映射为
$$
     m_z(u)-m_z(0)=\frac{z u}{C_z(C_z+D_z u)} .
$$
它在支撑上光滑趋向线性映射，导数不退化，负 $z$ 时幂带同一常相位，时间反向也不改实测试的 Fourier 模。原点附近的底边在 $t$ 的前两阶导数有同样的收敛和一致界，对去掉平移后的测试求导再用 (1) 即得。由此 (4) 可传到底边的对称主值积分。

再说明两个积分的一致控制。对 $A,B$ 大于固定正下界，(3) 右侧的第二项至多 $Ce^{\varepsilon |t|}$。第一项在底边同样成立，因为 $1-c+ce^t\ge\min(1,e^t)$。在上边用
$$
 \frac{e^t}{M_{-e^t}^2}\le
   \frac{1}{4c(1-c)\sinh^2((t-t_0)/2)},\qquad
          t_0=\log((1-c)/c).
$$
右边的 $2\varepsilon$ 次幂乘 $\cosh^{-2}(t/2)$ 的积分一致有界。事实上 $[c(1-c)]^{-2\varepsilon}\lesssim e^{2\varepsilon|t_0|}$，在 $|t-t_0|\le1$ 只需积分 $|t-t_0|^{-4\varepsilon}$，其余用 $e^{-2\varepsilon|t-t_0|}$。对 $c$ 在正紧子区间，奇点平移后的积分还一致绝对连续。因此[带下界](strip.md)中的两个修正积分可对每个 $c_0\in(0,1)$ 取极限，结果一致有界于全角 $0<c<1$。在 $\eta\to0$ 时，$d\sigma_\eta$ 的涂抹因子逐点趋一且模不超过一，所有上述支配仍有效。
