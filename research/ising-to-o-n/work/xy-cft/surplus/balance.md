# 任一伸缩不变概率的直臂平衡与单场移位

**原格推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取[方差单位磁场的聚点](../normalization.md)组成的紧空间 $\mathcal P$，伸缩作用记 $S_t$。用[直臂极限 (7)](../selection/contact.md#同一磁聚点的有限臂)及[条带极限 (5)](../comparison/tilted.md#条带率由磁聚点决定)，令
$$
     q_v(P)=e_P(v)/v,\quad \alpha(P)=\lim_{v\downarrow0}q_v(P),
       \quad z(P)=Z_P(2).
$$
此处 $\alpha$ 是[脉冲表的初斜率](../fixed/pulse.md#同一移动半径上的所有直臂)，不表示小角质量。确实 $e_P(0)=0$，$e_P$ 非负递增凹且 $e_P(v)\lesssim1+\log(1+v)$，故其无穷端斜率为零。固定 $v>0$ 时 $q_v,z$ 都为连续有界函数，$z$ 的连续性也可在所引条带收敛中逐个取充分晚实现点后作对角列得到。$\alpha$ 是非负下半连续函数，可先取值 $+\infty$。

## 结论

对任意伸缩不变 Borel 概率 $\rho$，不要求它由一条原格前缀得到，有
$$
 \boxed{\qquad
        \int\alpha\,d\rho=\int z\,d\rho,\qquad
          \sum_{j\ge0}\int(\alpha-q_{2^{-j}})\,d\rho\le C .
    \qquad}                                                         \tag{1}
$$
常数可同时用于全部 $\rho$。左式读**有号**差。右式是真实非负割线损失的可和性。特别对**每个伸缩不动场**，包括 W 的唯一极限，有 $\alpha=z$ 和同一可和界。

固定 $\lambda>0$，取 $k(t)=(\lambda/2)e^{-\lambda|t|}$。几乎每条轨道在任意晚期和任意早期都能取到一处 $Q=S_\xi P$，使
$$
 \boxed{\begin{aligned}
          \int_{\mathbb R} k(t)\alpha(S_tQ)\,dt
            &=\int_{\mathbb R} k(t) z(S_tQ)\,dt<\infty ,\\
          \sum_{j\ge0}\int_{\mathbb R}k(t)
                    [\alpha-q_{2^{-j}}](S_t Q)\,dt&<\infty .
 \end{aligned}}                                                     \tag{2}
$$
还可将 $k$ 换成有界、严格正、连续且有指数上尾的任一概率密度。这里的早晚只针对同一个极限场的伸缩参数，暂未保证在时刻 $\xi$ 对各半径分别有 $\alpha=z$。

## 逐个有限割线

采用[两半径输运的读数](../selection/transport.md#读数) $F_v,X$ 及原格的共同角度、格胞平均。若 $Y_{s_i}\to P$，$s_i\to\infty$，则对于每个固定 $t$，
$$
            F_v(s_i+t)\longrightarrow q_v(S_tP),\qquad
            X(s_i+t)\longrightarrow z(S_tP).
$$
在固定紧时间窗内这些收敛均可积分。确实 $X$ 一致有界，$F_v$ 在 $0<v\le1$ 由[短臂上界 (1)](../selection/contact.md#任一原格半径的短臂上界)至多为 $C/\sqrt v$。以下只先对固定的有限批 $v$ 作这种传递。

记 $\langle f\rangle_u=\int\psi(t-u)f(t)\,dt$，$\psi$ 为固定非负紧支 $C^1$ 概率密度。在[固定开角输运 (1)–(2)](../secant/local.md#结论)取两半径标签都为零，舍弃作功、开角导数及其它非负项，积分得
$$
      \int_u^{u+T} \langle F_v-X\rangle_w\,dw
          \lesssim_\psi 1+\log(1+|\log\epsilon|)
                                     +T\epsilon^{1/32}
                \qquad(0<\epsilon\le v^{16},\quad v\le1).            \tag{3}
$$
取 $u=s_i$，送格距，以 $\rho$ 对 $P$ 积分，用伸缩不变性。左端变为 $T\int(q_v-z)d\rho$。先令 $T\to\infty$，再令 $\epsilon\downarrow0$，得到 $\int q_v\,d\rho\le\int z\,d\rho$。

## 一条阶梯的多角账

为取得 (1) 的可和性，不能只对各 $v$ 使用单项的逆对数误差。取 $b_j=\pi 2^{-j}$，$v_j=2^{-8j}$，$j\ge j_0$，$j_0$ 足够大。记 $W_j(t)=W_{b_j}(e^t,e^t)$ 为单侧作功。对所有 $u\in\mathbb R,\ T\ge1,\ J\ge j_0$ 有
$$
                 \sum_{j=j_0}^{J}\int_u^{u+T}W_j(t)\,dt
                                                  \lesssim T+J .     \tag{4}
$$
确实，[单侧作功 (1)](../secant/work.md#作功的一致公式)在两端相减，按[逐尺度几何费用 (11)](../selection/bootstrap.md#闭口与局部求和)，第 $j$ 项至多为常数加上
$$
    m_{b_j}(u+T+c_j)-m_{b_j}(u+c_j),
                 \qquad c_j=\log\tan(b_j/2)=-j\log2+O(1).
$$
这里用到 $m_b(t)=\int_0^{e^t} l K(\pi-b,l)\,dl$，按角度单调上盖平均。写 $\beta_k=\arctan(2^{-2k-1}\sin(1/16))$。由[任意平移的阶梯](../selection/near.md#一阶矩与作功)第一节，即[固定阶梯比较 (5)](../selection/torque.md#用一条固定阶梯同时控制所有小角)，每个整数 $q$ 有
$$
         \sum_{k\ge k_0}\int_{2^{q+k}}^{2^{q+k+1}}
                        l K(\pi-\beta_k,l)\,dl\lesssim1 .
$$
选 $k=\lfloor j/2\rfloor-C_0$，$C_0$ 固定充分大，$j_0$ 相应增大，则 $\beta_k\ge b_j$。将 $m_{b_j}$ 的增量按二进距离档 $[2^m,2^{m+1}]$ 上盖，分配给 $q=m-k$。所有用到的 $q$ 都在长度 $O(T+J)$ 的同一区间，每一对 $(q,k)$ 只用至多两次。由非负性即得 (4)。该计数允许每个 $j$ 的时间窗先平移 $c_j$，也容许再加固定有界位移。

## 直臂损失的总和

在[局部反向比较 (3)](../selection/near.md#不含整盘增量误差的反向比较)中取 $n=2^j,\ b=b_j,\ v=v_j$。记其中两份非负条件信息之和除以 $v_j$ 为 $\mathcal C_j$。由同页 (6)，即
$$
       \mathcal G_{b_j}(t)=
              \frac1\pi\frac d{dt}M_{b_j}(e^t,e^t)-2 W_j(t) ,
$$
积分后得
$$
    \int_u^{u+T}\langle X-F_{v_j}+\mathcal C_j\rangle_w\,dw
       \ \lesssim_\psi\,
           1+\log(1+j)+T\sqrt{b_j}
                         +\int_u^{u+T}\langle W_j\rangle_w\,dw .
$$
端点只用[固定角势界 (1)](../secant/local.md#结论)。由 (4) 先对有限个 $j$ 求和得
$$
 \sum_{j=j_0}^{J}\int_u^{u+T}
              \langle X-F_{v_j}+\mathcal C_j\rangle_w\,dw
                       \lesssim_\psi T+ J(1+\log(1+J)).              \tag{5}
$$
尤其可舍弃 $\mathcal C_j$，按 (3) 后的次序，先取磁场极限再对 $\rho$ 积分，最后除以 $T$ 并让 $T\to\infty$。得到
$$
       0\le\sum_{j=j_0}^{J}\int(z-q_{v_j})\,d\rho\le C .
$$
每个加项都非负，令 $J\to\infty$，单调收敛先给 $\int\alpha=\int z$，再把每项换成 $\int(\alpha-q_{v_j})$。每两档之间只隔七个二进步，按单调性插入，其余有限个首档由 $\int\alpha\le C$ 统一控制，得 (1)。

例如 $c_P(v,w)=e_P(v)+e_P(w)-e_P(v+w)$ 满足
$$
       \sum_{j\ge1}j\int\frac{c_P(2^{-j},2^{-j})}{2^{1-j}}\,d\rho(P)
                              \le C .
$$
这是 $c_P(v,v)/(2v)=q_v-q_{2v}$ 逐项相减、再对非负尾求和。

## 在同一条轨道上取到等式

令 $g=\alpha-z$，取严格正指数核 $k$。由 (1)、Fubini 及不变性，几乎处处
$$
     b_P(x)=\int k(t)g(S_{t+x}P)\,dt
$$
对所有 $x$ 有限且连续，(2) 第二行也对整条轨道成立。先在 $x=0$ 积绝对值和非负级数，再将核平移，在有界位移内只增固定倍。一般连续核先用其指数上盖作同一支配即可。把这些性质限定在一个不变满测集内。对每个不变可测子集 $D$，
$$
                       \int_D b_P(0)\,d\rho(P)=0 ,
$$
正测时只需对条件不变概率应用 (1)。特别在整条轨道 $b_P\ge0$ 的集上，几乎处处 $b_P(0)=0$，对有理平移共同使用，再由连续性即得整条轨道恒零。$b_P\le0$ 同理。两个集都只需检查有理位移。

余下几乎每条轨道同时取正值和负值。由保持概率的单位伸缩的双向复返，对每个有理位移处的正、负事件分别应用，再取可数交，知这些符号在任意晚期和任意早期都出现。连续性给两侧任意远的零点，证得 (2)。

## 一份格距列上的次序

在 (2) 的 $Q$ 上可取实现点 $s_i\to\infty$，使 $v_i=2^{-i}$ 有
$$
    F_{v_i}(s_i+\cdot)\longrightarrow \alpha(S_\cdot Q),\qquad
             X(s_i+\cdot)\longrightarrow z(S_\cdot Q)
                                        \quad\text{于 } L^1(k\,dt).
                                                                    \tag{6}
$$
事实上对固定 $i$ 先按 $C/\sqrt{v_i}$ 和条带的共同上盖过积分，再取对角列使逼近误差小于 $2^{-i}$。因 (2)，两个误差连同 $q_{v_i}$ 到 $\alpha$ 的误差在 $i$ 上还可求和。可要求原格距来自任一既定实现列，先作固定伸缩 $\xi$，再取充分晚的子列。该式给出单个场律的正核净预算，未用移动角度下的全时间点态斜率。
