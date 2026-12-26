# 少量方向要达到一步精度必须含有远离零频率的平面波

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta=\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。取[有隙整层预测](label.md) $R(X)$，$|F|\le1$，$\operatorname{Var}R\ge a>0$。设 $A$ 有 $d$ 个实正交归一行 $a_i$，支在同一直径 $C L$ 的面片上，可包含两色。对任意固定 $0<\rho<1$，写
$$
        \Xi_\rho(A)=L^{-2}\sup_{|p|\ge L^{-\rho}}
                  \left\|\sum_i\widehat a_i(p)\widehat a_i(p)^*\right\|.
$$
则存在 $\eta=\eta(\rho)>0$，若 $d\le L^\eta$，
$$
  \boxed{\qquad
       \inf_g E|R(X)-g(A(\sqrt\beta X+N))|^2
           \ge \frac{c_a}{L^{1-\eta}+L\Xi_\rho(A)} .
            \qquad}                                                  \tag{1}
$$
这里 $N$ 是独立标准高斯表，$g$ 只要求可测。特别，若具有 $O(1/L)$ 的均方误差，则必有单位实系数表 $a$ 属于 $A$ 的行空间及 $|p|\ge L^{-\rho}$ 使 $|\widehat a(p)|\ge c' L$。这是[平移观察空间](aperture.md)中频率条件的加强。秩为小幂，允许低方差、高方差方向的任意混合。尚未排除在整个片上相位协调的高频方向。

## 分出切向低频

在频率环上取 $0\le\psi\le1$ 的光滑截断，在 $|p|\le L^{-\rho}$ 恒为一，在 $|p|>2L^{-\rho}$ 为零。写 $A=A_l+A_h$，在系数表上分别用 $\psi,1-\psi$ 作乘子。两矩阵的算子范数至多一。置
$$
   T=\sqrt\beta A X,\qquad V=I+\operatorname{Cov}T,\qquad
                       \|V^{-1/2}A_l\|_{\rm op}\le C L^{-\rho/4}.     \tag{2}
$$
最后一步由[面内谱 (2)](frequency.md#面内权重)及[柱曲率下的下界](../../lee/equation.md#两个方向的比较) $X_r\ge c r^{3/2}$，在 $\psi$ 支撑上 $W(p)\ge c L^{\rho/2}$，故 $V\ge c L^{\rho/2} A_l A_l^\top$。截断后的系数有快速衰减，原格线性读数及下文差分可按有限支撑逼近。最终的整层估计仍只用原来未拆分的有限片。

取 $|g|\le1$，以 $e$ 记 (1) 左侧该估计的误差。用[协方差椭球内平移 (1)](ellipsoid.md#平移界)，$H=L^{\rho/64}$，$\sigma=H^{-\nu/2}$，选 $\eta$ 足够小满足秩条件且 $d\sigma^2=o(1)$。令
$$
     g_*(x)=E_{N'}g(x+\sigma N'),\qquad
                    h(x)=E_{\gamma}g_*(x+\gamma)
$$
其中 $N',\gamma$ 为独立标准 $d$ 维高斯。写 $e_*=e+L^{-5}$。则
$$
 \begin{aligned}
     E|h(T)-R(X)|^2&\le C e_*,\\
     \sup_{|z|_V\le H^{-2}}
          E\big(|\nabla h(T+z)|^2+
                      \operatorname{Var}_\gamma g_*(T+z+\gamma)\big)
                                  &\le C e_* .                       \tag{3}
 \end{aligned}
$$
确实，$\gamma+\sigma N'$ 的密度在半径 $C\sqrt{d+\log L}$ 的球上至多为标准高斯密度的常数倍，球外概率至多 $L^{-6}$。故可把原误差传给 $g(T+\gamma+\sigma N')$。第一行用 Jensen。第二行用
$|\nabla h|^2\le\operatorname{Var}_\gamma g_*(\cdot+\gamma)$，
由高斯分部积分和一次混沌投影即得。后者至多是先给 $g$ 加独立移位 $\sigma N'$ 后各 $\gamma$ 方差的平均，故以 $f(x)=\operatorname{Var}_\gamma g(x+\gamma)$ 用椭球平移即得所需上界。

## 只平均高频部分的噪声

从 $[-\delta L,\delta L]^2$ 的整数位置选 $m=\lceil L^{3\eta}\rceil$ 个平移 $\tau_1,\ldots,\tau_m$，允许重复，$\delta>0$ 固定且不超过一。可使
$$
      \Lambda=\left\|\frac1m\sum_{j=1}^m
                    \tau_j^* A_h^\top A_h\tau_j\right\|
                   \le C\delta^{-2}\Xi_\rho(A)+C L^{-\eta} .         \tag{4}
$$
事实上先取均匀独立的平移。平均的期望用[补全平移的 Parseval 估计](aperture.md#两个读法)，因 $1-\psi$ 消去近零部分而给第一项。单项矩阵的 Hilbert–Schmidt 范数平方至多 $d$，故经验平均的均方 Hilbert–Schmidt 误差至多 $d/m$。

写 $A_l=C_l B$，$B$ 的行是 $A_l$ 行空间的一组正交归一基，$C_l=A_l B^\top$。若行空间为零，可加一行任意单位向量并取 $C_l=0$。记
$$
   S_j(X)=\sqrt\beta B\tau_j X,\quad I_j(X)=\sqrt\beta A_h\tau_j X,\quad
      T_j=C_l S_j+I_j,\qquad
      S=(S_1,\ldots,S_m)\in\mathbb R^q,\quad 1\le q\le md .
$$
把 $S$ 固定为参数 $s$，取
$$
          Q_s(X)=\frac1m\sum_j h(C_l s_j+I_j(X)),\qquad
                            Q(X)=Q_{S(X)}(X) .
$$
这是[带权估计 (2)](weighted.md#整段限制)可用的函数。具体在 $X+\beta^{-1/2}N$ 上取估计
$$
     G_s=\frac1m\sum_j E_{\gamma_j} g_*\big(
                    C_l s_j+I_j(X)+ A_h\tau_j N+\gamma_j\big),
        \qquad
          \operatorname{Cov}\gamma_j=I_d-A_h A_h^\top ,
$$
$\gamma_j$ 独立中心高斯，允许退化。于是 $Q_s=E_N G_s$，而且
$$
      \operatorname{Var}_N G_s\le \Lambda\,\frac1m
                    \sum_j\operatorname{Var}_\gamma
                            g_*(C_l s_j+I_j(X)+\gamma).              \tag{5}
$$
这是[共同噪声的估计 (2)](aperture.md#一份噪声同时做多次观测)对压缩矩阵的版本。将 $N$ 映到 $A_h\tau_j N+\gamma_j$ 的条件期望在第 $n\ge1$ 阶高斯混沌上对应 $(\tau_j^* A_h^\top)^{\otimes n}$，从高斯指数母函数或独立 Hermite 展开得到。其与伴随之积至多 $\tau_j^* A_h^\top A_h\tau_j\otimes I^{\otimes(n-1)}$。同样对偶后用 Cauchy 和各阶正交性即得 (5)。

## 在整段中冻结低频参数

令 $\varepsilon>0$ 来自[两平行格层差分 (1)](../screen/jump.md)，取
$$
         b=\lfloor L^{\rho/8}\rfloor,\qquad
            r=\sqrt q\,L^\eta b^{(1-\varepsilon)/2},\qquad M=2 q r .
$$
缩小 $\eta$ 使
$$
               M^2/b\le C L^{14\eta} b^{-\varepsilon}
                           \le C L^{-\eta},\qquad
                   C M L^{-\rho/4}\le H^{-2}.                        \tag{6}
$$
第二式用 $M\le C L^{7\eta+\rho/16}$。对 $1\le t\le b$ 以及 $S$ 的每个坐标用平行格层差分的充分高固定阶矩，再并界，得
$$
         \Pr\{\max_{0\le t\le b}|S(X_t)-S(X_0)|>r\}
                            \le C L^{-4}.                            \tag{7}
$$

写 $D_s=\{X:|S(X)-s|\le M\}$，以 $v_M$ 记 $q$ 维半径 $M$ 球的体积。在 (7) 的好事件上，至少有 $c v_M$ 体积的 $s$ 使整段留在 $D_s$，因为可取 $|S(X_0)-s|\le M-r$，且 $(1-1/(2q))^q\ge1/2$。于是把两端 $Q$ 换成 $Q_s$，对 $s$ 积分，利用[整段限制 (2)](weighted.md#整段限制)及平稳性得到
$$
 \begin{aligned}
    E|Q(X_b)-Q(X_0)|^2
        &\le C L^{-4}+\frac C{v_M}\int E\left[
           |Q(X)-Q_s(X)|^2+b\operatorname{Var}_N G_s
                                                   \,;\,X\in D_s\right]ds\\
        &\le C L^{-4}+ C(M^2+b\Lambda)e_* .                         \tag{8}
 \end{aligned}
$$
最后一行把 $s$ 换成 $S(X)+z$，此时在 $|z|\le M$ 上均匀平均。$C_l z_j$ 的欧氏长度至多 $M$，由 (2)、(6)，其 $|\cdot|_V$ 至多 $H^{-2}$。因此第一项用 Jensen、线段上的 Cauchy 和 (3) 得 $C M^2 e_*$。第二项用 (5)、(3) 得 $C b\Lambda e_*$。这一步必须先对固定 $s$ 使用带权整段估计，最后才让中心随 $X$ 变化。

## 回到原支撑

函数 $Q$ 本身仍只用原片和短平移。由正转移将 (8) 的时间步数增加到 $\lceil C_0 L/b\rceil b$，代价至多 $C L/b$。取 $C_0$ 充分大，用[任意块最大相关](../../continuity/maximal.md#结论)下控 $\operatorname{Var}Q$。由 (3) 及[有隙预测的切向平移](label.md#沿空间平移擦除重复的字母)，$\|Q-R\|_2\le C(\delta+\sqrt{e_*})$。结合 (4)、(6)、(8)，
$$
       a\le C(\delta^2+L^{-3})+
                    C\big(L^{1-\eta}+\delta^{-2}L\Xi_\rho(A)\big)e_* .
$$
按 $a$ 固定足够小的 $\delta$，即得 (1)。频率读法同[平移观察空间](aperture.md#两个读法)。
