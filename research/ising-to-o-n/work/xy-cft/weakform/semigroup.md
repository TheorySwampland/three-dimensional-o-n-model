# 用单侧角向界构造正时等距半群

**条件定理，研究推导待复核。** 取三维零场自由 XY 于 $\beta_\chi$ 的 [W](../normalization.md) 及[单侧等价条件](return.md#等价条件)正号一侧，常数记为 $K_0\ge0$，写 $h=1-K_0/2$。因此对 $b=B/2$ 有
$$
          \|bw\|\le c\|w\|_{\mathcal D},\qquad
     2\Im\langle Cw,bw\rangle\le K_0 C[w]
                    \quad(w\in\operatorname{Dom}C).
$$
$\mathcal D=\operatorname{Dom}\sqrt{1+C}$。下文只取 $t\ge0$，未假设反向图界。

## 结论

在形状重数空间，$b$ 在 $\mathcal D$ 上的对称实现取闭包后，$-ib$ 产生强连续的等距半群 $Z_t^+$。在全磁空间定义
$$
          Z_t=1\ \text{于真空},\qquad
          Z_t=
          \begin{cases}
              Z_t^+&p>0,\ R>0,\\
              S_{-t}^0&p>0,\ R=0 .
          \end{cases}
$$
这里 $p=P_v$，$R=\widehat R$ 为外楔交半径，$S_t$ 是[重数空间上的物理伸缩](../atlas/causal.md#有方向的嵌入)，$S_t^0$ 为其零半径限制。$Z_t$ 实现一族保真空的右楔正规端同态，与全部光面测度、$p,k=P_y$ 及物理伸缩交换。并且
$$
          P_u[Z_t\xi]\le e^{K_0t}P_u[\xi] .
                                                                    \tag{1}
$$
在质量重数空间取
$$
                 H=\mathsf M^2/4,\qquad U_t=S_t Z_t.
$$
则 $U_t$ 为等距半群，固定 $\ker R$，且
$$
    R U_t=e^t U_t R,\qquad
        \boxed{\qquad H[U_t\xi]\le e^{-2ht}H[\xi].\qquad}            \tag{2}
$$
若 $h>0$，便有 $\ker R\subset\ker\mathsf M$，因此一次磁向量在零半径完全没有投影。没有从一侧界得到半群满射。此处的条件允许 $0<h<d=\Delta-1/2$，在这个范围还不能直接使用[低谱判据](../copy/curvature.md)。

## 一个亏格为零

内积第二槽线性。若 $b^*z=-i z$，取 $w=(1+sC)^{-1}z$，则
$$
     2\langle z,(1+sC)^{-1}z\rangle
           =2\Im\langle z,bw\rangle
           =2s\Im\langle Cw,bw\rangle\le s K_0 C[w]\longrightarrow0 .
$$
末步用谱演算，故 $z=0$。因此 $1+ib$ 的像在闭包后稠密且闭，因 $\|(1+ib)w\|^2=\|w\|^2+\|bw\|^2$。于是 $-ib$ 极大耗散，按收缩半群定理给 $Z_t^+$。在生成元域上对平方范数求导得零，故半群等距。$C$ 有界谱段的并为 $b$ 的核心，因为它在 $\mathcal D$ 中稠密。

下文两次使用如下半群收敛步骤。若等距半群 $e^{tA}$ 定义于一闭子空间，收缩半群 $e^{tA_n}$ 定义于全空间，且在 $A$ 的一个核心上 $A_n v\to A v$，则在该子空间正时间强收敛。先在 $(1-A)$ 的核心像取得 $(1-A_n)^{-1}\to(1-A)^{-1}$ 强收敛，再由一致有界延至子空间。对 $v\in\operatorname{Dom}A^2$，用
$$
       v_n(s)=(1-A_n)^{-1}(1-A)e^{sA}v .
$$
$v_n(s),v_n'(s),A_n v_n(s)$ 在每个紧时间段上一致趋于 $e^{sA}v,Ae^{sA}v,Ae^{sA}v$，由连续轨道的紧性即可。对 $e^{(t-s)A_n}v_n(s)$ 积分导数，得到所称收敛，再用 $\operatorname{Dom}A^2$ 的稠密性。

以 $P_n=\mathbf1_{[0,n]}(C)$，取 $b_n=P_n b P_n$。对 $w_n(t)=e^{-itb_n}P_n w$，
$$
         \partial_t C[w_n(t)]
                    =2\Im\langle Cw_n(t),b w_n(t)\rangle
                                       \le K_0 C[w_n(t)] .
$$
在上述核心上 $b_n\to b$，故由半群收敛及下半连续性，
$$
             C[Z_t^+ w]\le e^{K_0t} C[w]\qquad(w\in\mathcal D).       \tag{3}
$$
$b$ 与每个[光面形状乘子](../modular/shape.md#结论)在 $\mathcal D$ 上交换，沿算子图闭包延拓，故 $(1+ib)^{-1}$ 及半群也交换。与 $b$ 自身的交换在生成元域成立，等距性遂给 $b[Z_t^+ w]=b[w]$ 于 $\mathcal D$。

## 右楔上的端同态

令 $G_t$ 实现 $(u,v,y)\mapsto(e^{2t}u,v,e^t y)$，用[倒振子漂移](../modular/drift.md) $V_s(t)=e^{itH_s/s}$。有
$$
                       G_{-t}V_s(t)\to Z_t
                   \quad\text{强收敛}\quad(s\to\infty).
                                                                    \tag{4}
$$
零半径用[高斯空间的强极限](../modulus/dilation.md#结论)。正半径上采用[算子笔的乘积核心计算](../modulus/sum.md#正半径上的强极限)，在 $p,Y,x=\log R$ 的光滑紧支张量乘有界 $C$ 谱向量上，
$$
        H_s\xi/s=P_u\xi/s+(L_Y-P-b)\xi,\qquad
              L_Y=i(Y\partial_Y+1/2),\quad P=-i\partial_x .
$$
该处算子域的推导只要求 $b$ 在测试上有表示，未使用自伴性。$i(L_Y-P-b)$ 在这些张量上的闭包是 $G_t Z_t^+$ 的生成元。为说明核心，先把 $L_Y,P$ 共同截在有界谱段。这些投影和半群交换，故在生成元图域逼近恒等。在截段上 $L_Y-P$ 有界，图范数与仅 $b$ 的图范数等价。可先以有限张量和逼近，再分别使用三者的核心，$Y$ 可在正负两段用对数坐标。由前节的半群收敛即得正半径上的 (4)。

写 $\mathcal M=M(W)$。每个 $W_s=G_{-t}V_s(t)$ 都保持真空且 $W_s\mathcal M W_s^*\subset\mathcal M$。即使 (4) 没有给出伴随的强极限，每个 $X\in\mathcal M$ 仍有
$$
        \alpha_t(X)=\mathrm{s}^*\!-\!\lim_s W_s X W_s^*
                  \ \in\mathcal M,\qquad
        Z_t X=\alpha_t(X)Z_t .
$$
事实上 $W_s X W_s^*\Omega\to Z_t X\Omega$，算子范数一致有界，移过反楔算子后在 $\mathcal M'\Omega$ 稠密集上收敛，对 $X^*$ 同理。故极限为保幺端同态，保持真空态。由该态的忠实正规性，检验正元有界递增网的上确界即得正规性。半群律由真空分离性和 $Z_t$ 的半群律得到。

## 传到零半径

[光向复制](../copy/pair.md#算子词的复制)的等距 $J$ 仍满足 $Z_t J=J(Z_t\otimes Z_t)$。只需在简单张量上看
$$
   Z_t X Y_a\Omega=\alpha_t(X)\,(\alpha_t(Y))_a\Omega,\qquad
               Y_a=e^{iap}Y e^{-iap},
$$
用 $Z_t$ 与 $p$ 交换。没有对 $Z_t^*$ 主张相同交织。

由 (3)、$b$ 形式保持及 $Z_t$ 等距，[物理能量估计](energy.md#低阶项)的正时间证明给出该文 (2)，对任意有界连续 $0\le f(r)\le r$，
$$
    \langle Z_t\xi,f(P_u)Z_t\xi\rangle
      \le(e^{K_0t}+\epsilon)P_u[\xi]
         +c_{\epsilon,t}\big(\|\xi\|^2+\|k\xi\|^2+\|J_G\xi\|^2\big)
$$
于固定正紧 $p,R$ 段和有界 $Y$ 段，$J_G$ 为 $G_t$ 的生成元。两份传递只在向量上用 $Z_t$，可以先用刚证的交织，再以 $f(P_u)$ 作配对。故[固定一枚正半径输入的推进](energy.md#用固定一枚正半径的输入)原样给 (1)。在 $4pP_u=k^2+\mathsf M^2$ 中将 $k$ 谱收向零，给 $H[Z_t\xi]\le e^{K_0 t} H[\xi]$。与 $S_t$ 的精确缩放合用得 (2)。

若 $h>0$，任取 $\xi\in\ker R$，以 $\xi_n\in\operatorname{Dom}\sqrt H$ 在原空间逼近。选 $t_n\to\infty$ 足够快使 $e^{-2ht_n}H[\xi_n]\to0$。因 $U_{t_n}\xi=\xi$，$U_{t_n}\xi_n\to\xi$，用 (2) 和下半连续性得到 $H[\xi]=0$。一次磁质量谱在零无原子，故没有一次零半径投影。
