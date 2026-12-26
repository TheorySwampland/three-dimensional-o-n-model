# 长层距上的扩散极限及其每根格轴的方差限制

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$。固定任一有质量点，即正实场 $hX$，或严格零场且 $\beta\notin\mathcal D_N$。用[真实质量](pole.md) $\tau>0$ 及一根横轴的二点 $G(l,y)$，$l\ge1$，$y\in\mathbb Z^2$。在第 $l$ 层按 $G(l,y)$ 归一抽取 $Y_l=y$。不同 $l$ 之间不指定耦合。

## 结论

存在一组对数密度一的正整数 $\mathcal L$，即 $\sum_{n\le M,n\notin\mathcal L}1/n=o(\log M)$。任取 $\mathcal L$ 中趋于无穷的序列，可取子列使得存在二维随机向量 $Z$，对每个 $s>0$ 都沿同一子列有
$$
       \frac{Y_{\lfloor ns\rfloor}}{\sqrt n}
                             \ \Longrightarrow\ \sqrt s\,Z ,
                                                                    \tag{1}
$$
并有所有固定阶矩收敛。$Z$ 具有正方形的空间对称性。对每个 $u\in\mathbb R^2$，$u\cdot Z$ 是有界方差的中心高斯混合。具体地，存在紧支撑于 $[0,\infty)$ 的概率测度 $\nu_u$ 使
$$
      \mathbb E e^{\mathrm i t u\cdot Z}
                       =\int e^{-t^2 D}\,d\nu_u(D).
$$
对两根横向格轴的单位向量 $e$ 有
$$
     \boxed{\qquad
               \operatorname{supp}\nu_e
                          \subset [0,\tfrac14\coth(\tau/2)].
            \qquad}                                                 \tag{2}
$$
混合中的方差是 $2D$。例如 $\limsup_{l\in\mathcal L}\mathbb E|Y_l|_2^2/l\le\coth(\tau/2)$。这里没有证得方差严格正、混合只取一个值或所有子列相同，也未去掉例外层距。与[有序区的长程局部极限](propagation.md)相比，(1) 不要求场变小，也不要求层距有上界。

## 极限的正谱和全部矩

置 $q=e^{-\tau}$，$w$ 为[层和的端点原子](pole.md#结论)。由[层谱与扩散尾](diffusion.md)，
$$
    F_l(p)=\sum_y G(l,y)e^{\mathrm i p\cdot y}
                =\int_{[0,q]}r^l\,d\omega_p(r)
                     \quad (p\in\mathbb R^2),\qquad
               q^{-l}F_l(0)\longrightarrow w>0.
$$
并且 $q^{-l}F_l(p)$ 在 $|\Im p|\le c$ 有界于 $C e^{C l|\Im p|^2}$，按两个坐标作 Cauchy 即可。常数允许依赖当前正质量点。

先对有理 $s>0$ 取共同子列，使
$$
         H_s(u)=\lim_n q^{-\lfloor ns\rfloor}
                          F_{\lfloor ns\rfloor}(u/\sqrt n)/w
$$
局部一致收敛到整函数，$|H_s(u)|\le C e^{Cs|\Im u|^2}$，$H_s(0)=1$。对实 $u$，取 $\omega_{u/\sqrt n}/w$ 在 $D=n\log(q/r)$ 下的推前。因总质量有界，在 $[0,\infty]$ 上弱紧。每个聚点限制到 $[0,\infty)$ 后有同一个 Laplace 变换
$$
                  H_s(u)=\int e^{-sD}d\nu_u(D).
                                                                    \tag{3}
$$
确实先取有理 $s>0$，被积式中的 $\lfloor ns\rfloor/n$ 换成 $s$ 使核的一致误差趋零。再由连续性和 Laplace 唯一性确定有限部分。因此实 $u$ 上对所有实 $s>0$ 都有极限，正规族使其关于 $u$ 仍为整函数并满足同一上界。各 $H_s$ 是相应极限分布的特征函数，按层归一因子 $q^{-\lfloor ns\rfloor} F_{\lfloor ns\rfloor}(0)/w\to1$。此处没有预先将 $H_s$ 当成 $H_1(\sqrt s\,u)$。

由 Cauchy 估计，$H_s$ 的 $2j$ 次齐次项在任意固定实方向 $u$ 上有界于
$$
                        C(C s|u|^2/j)^j\qquad(j\ge1).
$$
奇次项为零。取复标量 $t$，对 $H_s(tu)$ 在半径 $\sqrt{j/(Cs)}/|u|$ 上用整界即可。故 $s\downarrow0$ 时 $H_s(u)\to1$，即 $\nu_u$ 总质量为一。

## 对数平均与低次项

把缩放参数 $n$ 暂时允许为正实数，取
$$
         H^n_s(u)=q^{-\lfloor ns\rfloor}
                          F_{\lfloor ns\rfloor}(u/\sqrt n)/w.
$$
在 $s$ 的每个正紧区间和实 $u$ 的每个紧集上，这些函数沿 $n\to\infty$ 渐近等度连续。$u$ 用上节整界及 Cauchy，$s$ 则因 (3) 前的谱积分里 $D e^{-sD}$ 有界，取整只损失 $O(1/n)$。所有聚点组成一个紧集，以 $s,u$ 实紧集上的一致收敛为拓扑。将 $H^n$ 看成随机元，$n$ 在 $[1,M]$ 上按 $dn/(n\log M)$ 取值，取 $M\to\infty$ 任一聚点律。严格地，可先在 $s$ 上按网格 $1/n$ 将读数线性插值，再在连续函数的紧开拓扑中取极限，插值不变极限。恒等式
$$
                    H^{an}_s(u)=H^n_{as}(u/\sqrt a)
$$
及两端长度为 $|\log a|$ 的损失给出聚点律在此缩放下不变。以 $\mathbb E_*$ 记对该律取期望，则
$$
       \int e^{-sD}d(\mathbb E_*\nu_u)(D)
                  =\mathbb E_* H_s(u)=\mathbb E_* H_1(\sqrt s\,u).
$$
测度的可测性可用在 $e^{-D}\in[0,1]$ 上的多项式逼近得到。最右边为关于 $s$ 的整函数，因 $H_1$ 偶且有上节的一致整界。$s=0$ 处 $j$ 阶导数绝对值至多 $j!\,C(C |u|^2/j)^j$。从正轴在左边求导再令 $s\downarrow0$，得对所有 $j\ge1$，
$$
                  \mathbb E_*\int D^j d\nu_u\le (C'|u|^2)^j .
$$
所以对几乎每一份 $H$，所有有理 $u$ 都有 $\operatorname{supp}\nu_u\subset[0,C'|u|^2]$。由 Laplace 变换的连续性以及有界支撑上的弱紧性，可同时在全部实 $u$ 取此界。

现在对这样的 $H$ 逐阶确定 (3)。记 $m_j(u)=\int D^j d\nu_u$。支撑界给 $m_j(u)\le(C'|u|^2)^j$。写 $H_s$ 的 $2j$ 次齐次项为 $P_{j,s}$。归纳证明
$$
       m_j\ \text{为 }2j\text{ 次齐次多项式},\qquad
                            P_{j,s}=(-s)^j m_j/j!.
$$
$j=0$ 成立。减去低次项后除以 $(-s)^j/j!$，让 $s\downarrow0$。由 (3) 得 $m_j(u)$，由上节 Cauchy 界更高的项均趋零，所以 $m_j$ 是所需次数的齐次多项式的逐点极限，仍是同类多项式。反过来，对每个固定 $s$，(3) 在 $u\to0$ 时截到 $j$ 次的误差由支撑界至多为 $O_s(|u|^{2j+2})$，这就识别了 $P_{j,s}$。于是 $H_s(u)=H_1(\sqrt s\,u)$，得到 (1) 及一维混合表示。固定阶矩收敛由正规族或扩散尾即得。

上述缩放恒等式在所有极限族中刻画一个闭子集。每个对数平均的聚点律都集中于此子集，因而离它的距离超过任一固定正数的 $n$ 所占对数比例趋零。这里可以把实数 $n$ 换回整数，因 $[n,n+1]$ 上读数在实紧集的一致误差为 $O(1/n)$。对阈值 $1/j$ 依次取充分大的起点 $n_j$，保证从此以后 $[1,M]$ 中该坏集的对数比例至多 $1/j$。只在 $[n_j,n_{j+1})$ 中删去相应坏集，此前所删也属于此阈值的坏集，故余下集合 $\mathcal L$ 的对数密度为一。任何沿其取到的极限都满足缩放恒等式，再对这个确定性极限用同一整界给支撑界即可。

## 格轴上尖锐到首阶的谱限制

以下只取已经满足 (1) 的子列和横格轴 $e$。先说明所用的解析区间。置
$$
      a=4\sinh^2(\tau/2),\qquad y=2-2\cos p,\qquad
             z=\frac{\sqrt{a+y}-\sqrt a}{\sqrt{a+y}+\sqrt a}.
$$
$y\in[0,4]$ 对应 $z\in[0,q]$。将 $F_l(p e)$ 看成 $z$ 的函数，它在 $|z|<1$ 全纯且在复紧集上一致有界，不依赖 $l$。事实上固定时间频率 $k$，按 $e$ 方向取时间的正谱，几何求和给出
$$
     \widehat G(k,p e)
              =\int_{[0,q]}\frac{1-r^2}{(1-r)^2+r y}
                                                    d\omega_{(k,0)}(r)
$$
相应的坐标顺序作置换。因 $r\le q$，其在 $\mathbb C\setminus(-\infty,-a]$ 的每个紧集上有关于 $k$ 的一致界。取关于 $k$ 的第 $l$ 个 Fourier 系数即得。

取
$$
             \Psi(z)=\int_0^z\frac{dt}{\sqrt{t(q-t)(1-qt)}},
                      \qquad L=\Psi(q).
$$
先在上半平面取分支使 $\Psi$ 在 $[0,q]$ 实增。置 $b(z)=|\Im\Psi(z)|$，下半平面取共轭。$b$ 在 $|z|<1$ 除去 $[0,q]$ 后调和，连续至边界，在所去线段为零，在单位圆上等于一个常数 $B>0$。确实在两侧实间隙上 $\Psi$ 的实部分别为零与 $L$，故虚部可偶反射。对上半单位圆 $z=e^{\mathrm i\theta}$ 有 $(q-z)(1-qz)=-z|z-q|^2$，所以 $\frac d{d\theta}\Psi(z)$ 为实。其虚部在上半圆盘中非负，可直接用上述各边界值和最大值原理。对每个正整数 $m$，
$$
                  P_m(z)=\cos\big(\xi_m(L-\Psi(z))\big),
                       \qquad \xi_m=\pi m/L
$$
在 $|z|<1/q$ 全纯。两个平方根分支点 $0,q$ 被余弦的偶性和 $\xi_m L=\pi m$ 消去，沿实间隙由反射粘合。单位圆上有 $|P_m|\le e^{B\xi_m}$。

令 $m/\sqrt n\to1$，$k=\lfloor \sqrt m\rfloor$。对实 $z\in[0,q]$，以之对应于 $p$，取
$$
              A_m(z)=\frac1w\int (r/q)^k P_m(r)\,d\omega_{p e}(r).
$$
在此实段 $|A_m|\le C$。在 $|z|<1$ 按 $P_m$ 的幂级数用 $F_{l+k}(pe)$ 解析延拓。给任意 $\epsilon>0$，在略大于一的同心圆上有 $|P_m|\le e^{(B+\epsilon)\xi_m}$，由连续性选取半径，独立于 $m$。对每个 $q<d<1$，Cauchy 系数界遂给
$$
       |A_m(z)|\le C_{d,\epsilon} q^{-k}
                    e^{(B+\epsilon)\xi_m}\qquad(|z|\le d).
$$
对去掉 $[0,q]$ 的半径 $d$ 圆盘在 $\log |A_m|$ 上用最大值原理，得
$$
        |A_m(z)|\le C\exp\left(
                \frac{b(z)}{\min_{|z'|=d}b(z')}
                    [(B+\epsilon)\xi_m+k\tau+C_{d,\epsilon}]\right).
                                                                    \tag{4}
$$
前置 $C$ 取实段的同一常数，分母在 $d\uparrow1$ 时趋于 $B$。

现在取 $p=t/\sqrt n$，允许 $t$ 复。$z=p^2/(4a)+O(p^4)$，
$\Psi(z)=2\sqrt{z/q}+O(|z|^{3/2})$。故 (4) 给出关于 $t$ 的正规族，整函数极限 $A$ 满足
$$
               |A(t)|\le C\exp\left(
                     \frac{\pi}{L\sqrt{a q}}|\Im t|\right).
                                                                    \tag{5}
$$
此处先固定 $d,\epsilon$，最后令 $d\uparrow1,\epsilon\downarrow0$。

取实 $t$ 识别该极限。(3) 中 $n\log(q/r)$ 的有限部分在 $p=t/\sqrt n$ 时按测度收敛到 $D\mapsto t^2D$ 推前的 $\nu_e$，其总质量为一。乘权 $(r/q)^k$ 后总质量也趋于一。下界由任一有限区间内权一致趋于一给出，上界先用固定次幂代替 $k$，再由 $\omega_{p e}\to\omega_0$ 和端点原子重 $w$ 给出。因而可以只在 $n\log(q/r)$ 的有界集内求极限。由
$$
               L-\Psi(r)=2\sqrt{\frac{q-r}{q(1-q^2)}}
                                  +O((q-r)^{3/2})
$$
得到
$$
               A(t)=\int\cos\left(\frac{2\pi t\sqrt D}
                                            {L\sqrt{1-q^2}}\right)
                                                d\nu_e(D).
$$
右端因紧支撑也是整函数。取纯虚 $t$，被积函数为正，将其指数增长率同 (5) 比较，得
$\sup\operatorname{supp}\nu_e\le (1-q^2)/(4 a q)=\tfrac14\coth(\tau/2)$，即 (2)。
