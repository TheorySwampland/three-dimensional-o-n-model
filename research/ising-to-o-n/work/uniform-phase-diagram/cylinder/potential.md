# 长带上真实电流的空间分部求和

沿用[单层场](pin.md)和[各尺度的带](resistance.md)。记 $R=R_\delta$，$|R|=Al$，$l=\lfloor\delta A\rfloor$。在 $R$ 内用水平周期边和时间方向的自由端，写 $\nabla$ 为取一次定向的边差，$\mathcal L=\nabla^*\nabla$。内积不归一化。将[时间键电流](pin.md#三剩下的一项是实际电流) $J_i$ 放在起点 $i\in R$，定义
$$
       \bar J=\operatorname{av}_R J,\qquad
       \Psi=\nabla\mathcal L^+ J ,
$$
上标 $+$ 表示在常数上取零的广义逆。以下为研究推导，待复核。

## 结论

令 $G,D_b$ 为[电阻界 (2)](resistance.md#结论)中的事件和权，$b$ 取遍带内边。对所有允许的 $\delta$，
$$
  \boxed{\qquad
        \limsup_L \mathbb E_h\!
             \left[\mathbf1_G\operatorname{av}_b
                        D_b|\Psi_b|^2 (u_{i(b)}^2+z_{i(b)}^2)\right]
                   \le C\delta .
            \qquad}                                                 \tag{1}
$$
$i(b)$ 可取边的任一端点。本页的常数独立于 $k,j$，固定 $k$ 后的小量可以依赖它们。这里保留了振幅、两种终点概率和同一份真实电流之间的全部相关。

## 一　沿时间读出层均值

写 $B=B_\delta$。由电阻界，对于带内边的平均 $\operatorname{av}_{b\subset B}D_b^p$，可在 $G$ 上删去一个概率趋零的例外，使其余样本上该平均至多为固定常数。$R$ 也取相同处理。记所留事件为 $G'$。本节先在 $G'$ 上估计 $u$，$z$ 同理。以 $r$ 表示整数层号，写 $u^{(r)}$ 为层平均。对任意 $|r|\le 4l$，
$$
 \frac1A\sum_{x\text{ 水平}}
             |u_{(x,r)}-u_{(x,0)}|
    \le \frac1A\sum_{b\subset B}|\nabla_b u|
    \le C\sqrt{\delta\mathcal E} .                                  \tag{2}
$$
最后用电阻界和[总能量 (3)](pin.md#一两个端点概率)。而在水平面使用一阶 Poincaré 估计，有
$$
    \operatorname{av}_{i\in B}|u_i-u^{(i_3)}|
      \le \frac{CL}{|B|}\sum_{b\subset B}|\nabla_b u|
      \le C\frac{L}{\sqrt{Al}}\sqrt{\mathcal E} .
$$
第一步也可在层内对任意两点沿两条坐标段走，平均两端得到。右边在 $G'$ 上积分后趋零。

由 (2) 及后一式，$\operatorname{av}_{\Lambda_0}|u_i-u^{(0)}|$ 至多为 $C\sqrt{\delta\mathcal E}$ 加带内平均起伏。再由 $\operatorname{av}_{\Lambda_0}x\ge d$ 和 $0\le x_i\le1$，有
$$
         d\, u^{(0)}\le \operatorname{av}_{\Lambda_0}(x u)
                            +\operatorname{av}_{\Lambda_0}|u_i-u^{(0)}|.
$$
右侧第一项的平方期望至多为 $C/H$，见[单层场 (3)](pin.md#一两个端点概率)。带内平均起伏在 $[0,1]$ 内，可把一阶小量直接用于二阶。结合 (2) 再把删去的样本加回，得
$$
 \boxed{\begin{aligned}
 \limsup_L\mu\!\left[\mathbf1_G\max_{|r|\le4l}
                         \big((u^{(r)})^2+(z^{(r)})^2\big)\right]
          &\le C(H^{-1}+\delta)\le C'\delta,\\
 \lim_L\mu\!\left[\mathbf1_G\operatorname{av}_{i\in B}
           \big(|u_i-u^{(i_3)}|+|z_i-z^{(i_3)}|\big)\right]&=0 .
 \end{aligned}}                                                       \tag{3}
$$
尤其 $\limsup_L\mu[\mathbf1_G\operatorname{av}_R(u^2+z^2)]\le C\delta$。这里不主张第一层上的水平起伏本身趋零。

## 二　去掉空间常数后解一次 Poisson 方程

对任意确定实权 $a_i$，
$$
      \mathbb E_h\exp\left(\sum_{i\in R}a_i J_i\right)
                  \le\exp\left(\tfrac12\beta\sum_{i\in R}a_i^2\right).
                                                                    \tag{4}
$$
事实上新边的强度变成 $\beta\sqrt{1+a_i^2}$ 并带一个实转角。积分掉角度后 Fourier 展开的非负系数允许去掉这些转角，因全部场同向。再用强度增量上界即可。这也是[有序电流式 (3)](../../continuity/ordered-current.md#结论)的有限图证明。特别 $\|\sum_R J_i\|_4\le C\sqrt{Al}$。

令 $K$ 是正整数，定义
$$
  P_K(\lambda)=\frac1{12}\sum_{a=0}^{K-1}(1-\lambda/12)^a,\qquad
  \Psi^{(K)}=\nabla P_K(\mathcal L)J .
$$
因谱在 $[0,12]$ 内，对每条边 $b$ 及每个固定 $1\le q<\infty$，
$$
 \begin{split}
   \|\Psi_b\|_q+\|\Psi_b^{(K)}\|_q &\le C_q,\\
   \|\Psi_b-\Psi_b^{(K)}\|_q
             &\le C_q\big(\sqrt{\delta}+(1+K)^{-1/4}\big).
 \end{split}                                                         \tag{5}
$$
只需 $L$ 充分大。说明空间估计。水平 Fourier 和时间路径的余弦基给规范本征函数 $\phi$，本征值为 $\lambda$ 时 $|\nabla_b\phi|\le C\sqrt{\lambda/(Al)}$。时间因子在第 $j$ 个点为常数乘 $\cos(\pi a(j+1/2)/l)$，其中 $0\le j,a<l$。故由 (4)，第二个范数的平方至多为常数乘
$$
                \frac1{Al}\sum_{\lambda>0}
                           \frac{e^{-K\lambda/6}}{\lambda}.
$$
水平零频项至多 $Cl/A$。对水平非零频 $p$，此处用归一到 $[-\pi,\pi]^2$ 的频率，$\lambda\asymp |p|^2+(a/l)^2$，求时间频率的平均至多为
$$
          C e^{-c K|p|^2}\left(\frac1{|p|}
                                      +\frac1{l|p|^2}\right).
$$
固定 $\delta$ 后 $l\ge L$，第二项可并入第一项。再在二维频率格上分环求和至多为 $C(1+K)^{-1/2}$。去掉指数得第一行。这里关键是整个水平零频的贡献仍只在方差中花费 $O(\delta)$。

固定 $K$ 后，$\Psi^{(K)}$ 除了两端 $O(K)$ 层，都只是固定范围的有界局部函数。因此对任意固定 $q<\infty$，
$$
       \lim_{L\to\infty}
       \mathbb E_h\left(\operatorname{av}_{b\subset R}
                           |\Psi_b^{(K)}|^q-C_q\right)_+=0,         \tag{6}
$$
这里 $C_q$ 也与 $K$ 无关。确实内部使用的核是在全格上的相同多项式，系数平方和至多为常数乘格点 $1/\lambda$ 的积分，三维中有限。在每个定向纯态用 (4) 的全格版本即有一致 $q$ 阶矩。再用[纯态替换 (4)](resistance.md#一强场下选到的方向)即得 (6)。靠近两端的项对固定 $K$ 按有界性去掉。

## 三　同时使用两种随机权

用 $p=1.01$ 和 $p'=p/(p-1)$。在概率与空间平均的乘积上作 Hölder，(2) 式电阻界及 (5) 给
$$
      \limsup_L\mathbb E_h\left[\mathbf1_G
                \operatorname{av}_{b\subset R}
                    D_b|\Psi_b-\Psi_b^{(K)}|^2\right]
            \le C(\delta+(1+K)^{-1/2}).
$$
这一步只需用 $u,z\le1$。

固定 $K$ 后，对 $\Psi^{(K)}$ 项可把 $u_{i(b)}$ 换成所在层的平均。事实上该局部项有固定上界，(3) 第二行对任意固定幂次仍成立，故再按 $p,p'$ 用 Hölder 即可。对于 $z$ 同样处理。剩下的平均至多为
$$
  \max_{|r|\le4l}\big((u^{(r)})^2+(z^{(r)})^2\big)
       \big(\operatorname{av}_{b\subset R} D_b^p\big)^{1/p}
       \big(\operatorname{av}_{b\subset R}|\Psi_b^{(K)}|^{2p'}\big)^{1/p'} .
$$
在 $G$ 内后两项都可截到固定常数，只产生期望趋零的误差。具体地，超出定值的幂次部分在一阶均值中趋零，乘积再用 $p,p'$ 的 Hölder，第一项至多二。由 (3) 第一行得到 $C\delta$。最后送 $K\to\infty$ 即证 (1)。
