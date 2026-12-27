# 不变事件内两份深度的比值

**研究推导，待复核。** 用[平面热步分解](green.md#固定一片水平面积)的 $\rho,(X,Y),\mathcal A,\sigma_{\mathcal A}$ 和半空间坐标 $k0=(x_k,y_k)$，仍在三次物理底荷上。$\mathcal I$ 表保球不变事件，$\sigma$ 为 $\sigma_{\mathcal A}$ 在其上的限制。令 $a$ 为满足
$$
                a\ge0,\qquad \int a\,d\rho=\int u_z a\,d\rho=1
                                             \quad(z\in B)
$$
的角函数。这里 $B$ 是单位球。可取 $a=u$ 或[非零热调和入口 (2)](../pairball/affine.md#结论)的 $a=p_b$。

## 保留一份方向

写
$$
              T_p a=Y^{-p}\int_{\mathsf G} y_k^p U_k a\,dk .
$$
$p=0$ 时为普通群平均 $Ta$，其余取实数时先允许无穷。它们都 $\mathcal A$ 可测，因为水平平移不改 $y_k$，左乘正伸缩将 $y_k$ 乘以同一因子，恰与 $Y^{-p}$ 抵消。当 $-1<\Re p<3$ 时各积分几乎处处绝对收敛，并且
$$
          \boxed{\qquad
             \int T_p a\ T_{2-p}u\,d\sigma_{\mathcal A}
                          =\frac{\Gamma(1+p)\Gamma(3-p)}2 .
                 \qquad}                                            \tag{1}
$$
因此
$$
                 d\mathbb P_a=2 T_1 a\ T_1u\,d\sigma_{\mathcal A}
$$
是概率。对此概率，给定 $\mathcal A$ 后从下面两份条件律**独立抽取** $D_a,D_u>0$，
$$
         \Pr(D_a\in E\mid\mathcal A)
          =\frac{Y^{-1}\int_{\mathsf G}
                    y_k\mathbf1_{\{y_k/Y\in E\}}U_k a\,dk}{T_1 a} ,
$$
$D_u$ 用 $u$ 替换 $a$。只需在分母正的部分定义。则
$$
              \boxed{\qquad
             \frac{D_a}{D_a+D_u}
                    \ \text{在 }(0,1)\text{ 上具有密度 }6r(1-r).
                    \qquad}                                         \tag{2}
$$
特别 $\log D_a-\log D_u$ 的方差恰为 $\pi^2/3-2$，与输入 $a$ 无关。它分成两个条件方差的均值与条件均值差的方差。该式允许两份深度有任意大的共同对数位移。

## 去掉共同的平移和伸缩

先令 $p$ 为实数，记 $q=2-p$。在 $\rho$ 图以窗 $E=\{X\in[0,1)^2,\ 1<Y<e\}$ 积分。把 $T_q u$ 的变量记 $k$，$T_p a$ 的变量记 $kg$。用 $k=N_x L_y R$ 分解，$R\in SO(3)$，$dk=c_* d^2 x\,dy\,dR/y^3$，有
$$
 \begin{aligned}
 c_*\int T_p a\,T_q u\,d\sigma_{\mathcal A}
     &=\int_{\mathsf G}dg\int_{\mathsf G}dk\, y_k^q y_{kg}^p
                   \int\mathbf1_E U_k(u\,U_g a)\,d\rho\\
     &=c_*\int_{\mathsf G}dg\int dR\,y_{Rg}^p
                                            \int u\,U_g a\,d\rho .
 \end{aligned}
$$
首行用 $Y^2$ 积掉限制窗。次行用 $y_{kg}=y\,y_{Rg}$，把 $k$ 移到窗，沿 $x$ 积分消去水平限制，再对 $dy/y$ 积分恰有一份单位对数长度。

按[正底权的搬动 (3)](../pulse/orbit.md#在不变事件上计算密度)，内积是 $(1-|g0|^2)^3$，这里模长在球图。$dg$ 的球心像乘该因子就是均匀球体概率，可吸收旋转 $R$。该概率在半空间图的深度密度为
$$
             \frac1\kappa\int_{\mathbb R^2}
                  \frac{8\,d^2x}{((1+y)^2+|x|^2)^3}
                                =\frac3{(1+y)^4}.
$$

故当 $-1<p<3$ 时乘 $y^p$ 积分即得 (1)。先取 $a=u$，两个因子都严格正，故各自有限。其余 $a$ 同样得到 $T_p a$ 有限。对复数用实部绝对支配，(1) 仍成立。于是 (2) 中深度比的对数有特征函数
$$
              E_{\mathbb P_a}\!\left[(D_a/D_u)^{i\omega}\right]
                =\Gamma(2+i\omega)\Gamma(2-i\omega)
                =(1+\omega^2)\frac{\pi\omega}{\sinh\pi\omega}.
$$
即是 $\log(r/(1-r))$ 在 $6r(1-r)\,dr$ 下的特征函数，证明 (2) 及方差式。两份对数各自的全局二阶矩未必有限。条件方差公式可先在给定事件域之后应用，两份条件律独立且差有二阶矩时各自有二阶矩，再积分即可。

还可读出这些条件深度律的确切内容。$a=u$ 时 $U_k u=(1-|k0|^2)^3u_{k0}$，故 $T_pu$ 就是保球点后验在半空间图中对 $(y/Y)^p$ 的矩。$D_u$ 因而按点后验再作一次深度加权。$D_a$ 仅使用由 $a$ 在保球轨道上给定的深度加权律，不要求 $a$ 本身是正底态。

## 调和输入的平面热步

现取 $a_t=p_{\exp t}$，$m(t)=T a_t$。对任意 $s>0$ 有
$$
      \boxed{\qquad
           S_s m(t)=\int_{\{y_k>s\}}
                          U_k a_{t+\log(1-s/y_k)}\,dk .
               \qquad}                                              \tag{3}
$$
这里的平面热步 $S_s$ 作用于由 $m(t)$ 给出的保球不变角函数。证明按[平面单步压缩 (4)](green.md#单步压缩)同样取同心球共轭 $R_\alpha$，其几何半径记 $r_\alpha(k)$，再用[入口热步式 (3)](clock.md#热步和保球群的局部平均)。于是
$$
              R_\alpha m(t)=\int_{r_\alpha(k)>0}
                                U_k a_{t+\log r_\alpha(k)}\,dk .
$$
左端在 $u\,d\rho$ 下的一阶极限仍成立，因为 $m(t)\in L^1(\sigma)$。右端对每个 $y_k>s$，$r_\alpha(k)\to1-s/y_k$。由[入口的一阶连续性](../pulse/orbit.md#一次远距离热步怎样搬动全群平均)及 $\int u U_k a_b\,d\rho=(1-|k0|^2)^3$ 识别内层一阶极限，群积分用该共同的可积界。这给出 (3)。

对 $0<\Re p<2$ 以 $V_p$ 表[两步深度积分](green.md#结论)的算子。于是
$$
                V_p m(t)=T_p\left(
                      \int_0^1 r^{p-1}a_{t+\log(1-r)}\,dr\right) .  \tag{4}
$$
确实按 (3) 取 $s=r y_k$ 即得。取实部绝对支配，(1) 给出右侧对 $T_{2-\Re p}u\, d\sigma_{\mathcal A}$ 的一阶可积性。这也说明对有界 $t$ 段可在这个空间内作积分。

置
$$
        Z_{\omega,N}=\frac1N\int_0^N e^{-i\omega t}a_t\,dt,
                                  \qquad w_{\omega,N}=T Z_{\omega,N}.
$$
移积分的两端点可得
$$
       \left\|V_p w_{\omega,N}
                   -\mathrm B(p,1+i\omega)\, T_p Z_{\omega,N}\right\|_{
                     L^1(T_{2-\Re p}u\,d\sigma_{\mathcal A})}
                      \le\frac{C_{\Re p}}{N}.                       \tag{5}
$$
确实对给定 $r$ 的误差由 (1) 乘 $2|\log(1-r)|/N$，对 $r^{\Re p-1}dr$ 可积。按[不变事件的尺度读数 (7)](clock.md#一整段频率的同时逼近)，在小频带内 $w_{\omega,N}$ 的一阶范数可一致接近一。不要求撤掉 $T_p$ 后仍有相同的条件概率。

## 对数误差

在 $\mathbb P_{a_t}$ 下，保球不变整数测量 $\tau$ 仍满足
$$
          \lim_{M\to\infty}\sup_{t\ge0}
                   \mathbb P_{a_t}(|\tau-t|>M)=0 .                 \tag{6}
$$
这里把 $\mathcal I$ 上的测量原样读为 $\mathcal A$ 上的函数。取 $p=1$，由 (4) 对任意非负有界不变测试 $f$，
$$
 \begin{aligned}
        \int_0^1 E_{\mathbb P_{a_{t+\log(1-r)}}}f\,dr
             &=2\int f\, V_1 m(t)\,T_1u\,d\sigma_{\mathcal A}.
 \end{aligned}
$$
右侧一般不等于 $\int f\Pi_1 m(t)d\sigma$，因为第一槽是 $f\,V_1 1$，不是 $V_1 f$。为避免这点，直接把上述去掉共同平移的计算乘 $f$，得到
$$
       E_{\mathbb P_{a_t}} f
               =2\int f a_t\, \Xi\,d\rho,\qquad
       \Xi=\int_{\mathsf G}\left(\int y_{Rg}\,dR\right)
                                               U_{g^{-1}}u\,dg .
$$

若球图中 $|g0|=b$，由球面均匀积分
$$
             \int y_{Rg}\,dR
                =\frac{1-b^2}{2b}\log\frac{1+b}{1-b}\le1 ,
$$
$b=0$ 处取连续值。故 $\Xi\le Tu=1$，给出
$$
                 E_{\mathbb P_{a_t}}f
                       \le2\int f m(t)\,d\sigma .
$$
代入[尺度读数 (1)](clock.md#结论)即证 (6)。相同计算还给不变事件之间的逆向绝对连续性，在 $|g0|\le b$ 的内段上该旋转平均至少为某个 $c_b>0$，而 $\int u U_g a_t\,d\rho$ 在 $|g0|>b$ 的群积分为 $1-b^3$。因此对 $0\le f\le1$，
$$
             \int f m(t)\,d\sigma
                 \le (2c_b)^{-1} E_{\mathbb P_{a_t}}f+1-b^3 .
$$
这里的两个比较限于 $\mathcal I$。未由深度比的确定律推出各自的后验集中或不集中。
