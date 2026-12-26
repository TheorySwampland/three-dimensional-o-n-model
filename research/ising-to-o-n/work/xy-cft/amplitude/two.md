# 两平行硬端的贯穿路上占据

**研究推导，待复核。** 沿用[六个半空间](face.md)的自由临界三维 XY 与非零全格距极限。令纵场 $h=u+v$ 的支撑分别位于两个相反半空间 $\{x_1>R\}$、$\{x_1<-R\}$，有限图普通边可任意削弱。取 $w=W_{\lfloor R/2\rfloor}$，$s\le R/20$，$e_s=w/a_s\le\epsilon_0$，$\Gamma_r=r^3 b_r$。在两硬端均远离的中央区域 $\{|x_1|\le R/4\}$ 取边长 $s$ 的立方体 $Q$。记 $D_F=\sum_{x\in F}T_x$，$T_x=1-p_x^2$ 是实色路的绝对时间。

对任意 $0<\eta<2$、$0<d<3-D_2$ 及充分大的 $k$，
$$
  \boxed{\quad
    \int\left(\sup_{\substack{F\subset Q\ {\rm 立方体}\\
                         r=\text{边长}(F)\ge1}}
               (s/r)^d\,D_F/\Gamma_s\right)^k d\mu_{uv,h}
                       \le C_{k,d,\eta}e_s^{2-\eta}.
  \quad}                                                           \tag{1}
$$
只求 $D_Q$ 的一阶矩时右边可取 $C e_s^2$。测度总质量是相对端角曲率 $\mathcal T=K_h(u,v)$，故对真正贯穿条件下的概率，以上两式均可除以 $\mathcal T$。切向两坐标没有侧壁距离要求。

## 平行层

先取中央一枚与端面平行的边长 $r\le s$ 的方块 $A$。对 $k$ 枚分离距离至少 $\delta r$ 的互异标记，采用[同一场路的换色 (6)](layer.md#一条场路穿过多个标记)，$k$ 为偶数，右边只含层内中性磁矩。把原图和纵场增大为全格两半空间内各取同一个大常数的场。此时关于两切向轴有平移及反射对称。该层磁化至多为 $w$，于是[分离二荷的固定阶上界](layer.md#分离二荷的固定阶上界)适用，且常数 $B$ 一致有界。由同文分格，取充分大偶数 $k$ 即有
$$
                     \int D_A^k\,d\mu_{hh,h}\le C_k(r^2 b_r)^k.
$$
底层单点直接用 $\int T_x=2\langle z_x^2\rangle_h\le 2$。一阶用[带场二荷](planar.md#从一枚真实场腿消去二荷上界的对数)，将同点磁矩也增边增场后得
$$
                 \int D_A\,d\mu_{hh,h}
                            \le C e_r^2 r^2 b_r,\qquad e_r=w/a_r .
$$
同一体盒 $F$ 的 $r$ 层用 Minkowski，加上正测度 $2\mu_{uv,h}\le\mu_{hh,h}$ 得相应的 $D_F$ 上界，单位换成 $\Gamma_r$。对所需任意 $k\ge1$，在一阶与足够高的阶之间插值，
$$
                 \int D_F^k d\mu_{uv,h}
                                \le C_{k,\eta} e_r^{2-\eta}\Gamma_r^k .
                                                                    \tag{2}
$$
对 $k$ 充分大，用 $e_r\lesssim e_s$、$\Gamma_r/\Gamma_s\le C_\rho(r/s)^{3-\rho}$，其中 $D_2<\rho<3-d$。同[小盒的总上占据](occupation.md#允许重访)按档求和，每档费用至多 $C_{k,d,\eta}e_s^{2-\eta}(r/s)^{k(3-\rho-d)-3}$，即得 (1)。

## 按本窗占据加权

记 (1) 的上确界为 $Y$。对任意 $\lambda>0$ 和 $d<3-D_2$ 均有
$$
            \int \frac{D_Q}{\Gamma_s}Y^\lambda\,d\mu_{uv,h}
                          \le C_{\lambda,d,\eta} e_s^{2-\eta} .
$$
在 $Y\le1$ 用一阶上界，在 $Y>1$ 用 (1)，因 $Y\ge D_Q/\Gamma_s$。未加权的小阶不可直接从 (1) 作 Hölder 得到同样结论，因总质量可以很大。特别仍缺少占据极小但已经触及本窗的路径的上界。
