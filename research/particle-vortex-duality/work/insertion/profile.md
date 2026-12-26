# 连续真空净流的横向分布与局部压强

**条件定理，研究推导待复核。** 在[压强恢复](recover.md)的设定中，假设临界标准柱曲率全尺度一致有界。以下只测两条方向相反的长带，沿带方向保持同一个测试轮廓，横向允许任意大小和变号。两条带让流在有限处折回，测试本身仍是全格自由态的紧支光滑窗。

令 $D=(0,1)\times(-1,1)$，给实 $u\in C_c^\infty(D)$，先延零再令 $u_{\rm o}(y,z)=u(y,z)-u(-y,z)$。对 $A\ge16$ 取光滑 $0\le\chi_A\le1$，在 $|x|\le A-4$ 上等于一，在 $|x|\ge A-3$ 上等于零，各阶导数界与 $A$ 无关。记
$$
      f_{A,u}(x,y,z)=\chi_A(x)u_{\rm o}(y,z)e_x,\qquad
        V=4A L^3,\qquad
      Y_{R,A,L}(u)=V^{-1}X_R(f_{A,u}(\cdot/L)).
$$
$X_R$ 为格距 $1/R$、逆温 $0<b\le\beta_\chi$ 的精确线积分净流。则
$$
 \boxed{\quad
  \lim_{\min(A,L)\to\infty}
      \sup_{\substack{R\ge1\\0<b\le\beta_\chi}}
      \left|\frac1V\log\mathbb E e^{V Y_{R,A,L}(u)}
                    -\int_D\mathcal G_R(u(y,z))\,dy\,dz\right|=0 .
                \quad}                                                \tag{1}
$$
这里 $\mathcal G_R(s)=R^3g_b(s/R)$。式中 $V$ 已计入两条带。误差对于支在 $D$ 的同一紧子集、具有共同二阶光滑界的一族 $u$ 一致。长度比 $A$ 和物理横宽 $L$ 可以同时按任意相对速度增加。

若 $R\to\infty$ 的同一列有一分量真空流极限 $X$，以 $Y_{A,L}$ 表 $Y_{R,A,L}$ 中改用连续流 $X$。则
$$
 \boxed{\qquad
          \lim_{\min(A,L)\to\infty}\frac1V\log
                 \mathbb E e^{V Y_{A,L}(u)}
                        =\int_D\mathcal G_X(u(y,z))\,dy\,dz ,
              \qquad}                                                 \tag{2}
$$
$\mathcal G_X$ 为[由全格真空流唯一确定的化学势曲线 (3)](recover.md#连续极限唯一决定热力学曲线)。此处只用连续场的实际随机变量。没有对其空间切口假设独立性。

## 一致上界

按[非均匀测试的切口分块](width.md#一致逼近与非均匀长波上界)，取固定的 $H,K$，在 $L$ 足够大后估计对数矩。所有与支撑相交的长方盒的物理体积和至多 $C A L^3$，窗和横向差分满足同一界。故除以 $V$ 以后分块的每个误差仍与 $A$ 无关。第一项在每盒由上确界换成逐点值时，$x$ 方向的导数也有统一界，误差为 $O((H+K+1)/L)$。积分上界为
$$
          \frac1{4A}\int_{\mathbb R^3}
                 \mathcal G_R(\chi_A(x)u_{\rm o}(y,z))\,dx\,dy\,dz
                      \le\int_D\mathcal G_R(u).
$$
先送 $L$，再按所引证明放开分块参数即得上界。

## 每只管只保留长边上的常数值

取固定 $0<\rho<1,\ 0<\eta<1/10$ 及充分大 $K$，沿用[填管几何](recover.md#在一个盒内填入长方环管)。具体用
$$
  r=\lceil K R\rceil,\qquad w=4\lceil r/(1-\eta)\rceil,\qquad
  a=\lceil 2(1+\eta) w\rceil,\qquad W_0=8r+1 .
$$
固定充分小的 $\epsilon>0$，使 $u$ 支在 $(2\epsilon,1-2\epsilon)\times(-1+2\epsilon,1-2\epsilon)$。以格步 $a$ 分别在 $[\epsilon LR,(1-\epsilon)LR]$ 及 $[-(1-\epsilon)LR,(1-\epsilon)LR]$ 取样，得到短半边长 $D_2$ 和中心高度 $k$。长半边长 $D_1=\lfloor(A-2)LR\rfloor+D_2$。令 $\mathcal B$ 为全部自由管的互不相连并图。记第 $i$ 只管的 $u_i=u(D_2/(LR),k/(LR))$，按上臂向正 $x$ 方向的约定读绕数 $W_i$。

当 $L$ 充分大，所有 $x$ 正边在 $\chi_A(x/L)$ 非零的部分都处在两根长直臂中，因为 $D_1-w>(A-3)LR+1$。在第 $i$ 管的两臂上，将测试的横向值分别替成 $u_i,-u_i$。每臂任一横截面的总净量都不变，且二臂分别为 $W_i,-W_i$。在 $\mathcal B$ 上有精确等式
$$
                 X_R(f_{A,u}(\cdot/L))=Y+E,\qquad
          Y=2L\left(\int_{\mathbb R}\chi_A(x)\,dx\right)
                              \sum_i u_i W_i .
$$
这里 $E$ 是替换差额的线积分。由于长边上的权直接保留 $\chi_A$，不用取长方周的角点延拓，常数不随 $A$ 增大。

令 $B_i=4(D_1+D_2)+Cw$，$C$ 取自[长方管全部荷的绕数下界 (2)](recover.md#反射帽可占任意固定比例的横宽)。对 $L$ 充分大，
$$
        2 LR\int\chi_A\ge (1-6/A) B_i,\qquad
                               B_i\ge4(A-3)LR .
$$
每管单独以 $q$ 的符号对齐 $u_i$ 后，在 $\rho Y$ 的指数矩下界中对全部整数 $q$ 取最优，得到
$$
      \log\mathbb E_{\mathcal B} e^{\rho Y}
          \ge\sum_i\left[
            4(A-3)L\,\frac{W_0^2}{R^2}\,
                \mathcal G_{R,r}\big(\rho(1-6/A)u_i\big)-C_\eta
                   \right].
$$
$\mathcal G_{R,r}$ 是同温度横宽 $W_0$ 的自由柱压强。管数至多 $C (L/K)^2$。除以 $V$，第一项即为
$$
     (1-3/A)\,(W_0/a)^2\int_D
                     \mathcal G_{R,r}\big(\rho(1-6/A)u\big)+o_L(1),
$$
由面积元 $(a/(LR))^2$ 的 Riemann 和得出。余项对 $A\ge16$ 统一，因为压强族在紧区间一致 Lipschitz。

## 余表只需局部估计

在每只管的支撑上，余表的普通边权 $B$ 满足
$$
             R\|B\|_\infty+R^2\|\Delta B\|_\infty
                                      \le C_u (K+1)/L .
$$
对一根臂在测试区域附近，直接延拓 $\chi_A(u_{\rm o}\mp u_i)$，坐标按 $LR$ 缩放。相距至多 $O(R)$ 的延拓点与该臂中心横向位置相差 $O((K+1)R)$。短边和角附近则测试恒零。故上式在每个所需局部格盒有相同延拓界。每管只要 $O(A L(K+1)^2)$ 张尺度 $R$ 的格盒。将[远离正场的小测试 (2)](guard.md#离正场有一段距离的小测试)用于每只无场自由管，利用管之间独立，得到
$$
        \frac1V\log\mathbb E_{\mathcal B} e^{-\rho E/(1-\rho)}
                               \le C_{\rho,u}(K+1)^2/L^2 .
$$
于是按 Hölder 将 $\rho Y$ 写成 $\rho(Y+E)+(1-\rho)(-\rho E/(1-\rho))$，并按纯虚增边把原测试补回全格。因对数矩非负，可将其前面的 $\rho$ 放至一。先送 $L,A$，再由[自由横宽一致逼近](width.md)送 $K$，最后 $\rho\uparrow1,\eta\downarrow0$，即得 (1)。固定 $A,L$ 时[自由体积窗的指数界](torus.md#一个二阶输入)给沿连续列的指数矩一致可积性，故 (2) 立即成立。

## 尺度不变时的固定窗幅度

若还在临界温度，$X$ 具有尺度不变性，则 $X(f(\cdot/L))$ 与 $L X(f)$ 同律，并有 $\mathcal G_X(s)=c_*|s|^3$。于是
$$
        \lim_{\min(t,A)\to\infty}
            \frac1{4A t^3}\log\mathbb E e^{t X(f_{A,u})}
                              =c_*\int_D |u|^3 .
$$
该式仍要求纵横比 $A$ 趋于无穷。对于固定的有限纵横比，这里尚无精确的高剂量系数。
