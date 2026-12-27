# 任一子球给出的相位转移

**研究推导，待复核。** 取[调和入口律 (1)–(2)](affine.md)的假设，仍用 $d\rho=W^2dq,\ u_z=e^{z\cdot P}v/W,\ u=u_0$。在 $\rho$ 图中读子球算子，记作 $J_{z,r}$。用 $p_t$ 表该页 $p_{\exp t}$，本页下标是对数尺度。也可先沿球心旋转群作固定的概率平均，特别可取 Haar 平均。因 $U_k J_{z,r}U_k^*=J_{kz,r}$ 及 $U_k u=u$ 对 $k\in SO(3)$ 成立，仍有
$$
      \int u_w p_t\,d\rho=\int p_t\,d\rho=1,\qquad
             J_{z,r}^* p_t=r^3 p_{t+\log r}.
$$
下文若使用[对数半径的估计](decoder.md)，就取其中已知有逃逸的未平均族或球心 Haar 平均族。

## 有限平均

取 $N>0,\ \omega\in\mathbb R$，令
$$
       B_N=\frac1N\int_0^N p_t\,dt,\qquad
       Z_N=\frac1N\int_0^N e^{i\omega t}p_t\,dt,\qquad
       Q_N=Z_N/B_N .
$$
分母为零处取 $Q_N=0$，有 $|Q_N|\le1$。对 $w$ 在单位开球内，置
$$
                    M_N(w)=\int u_w B_N |Q_N|^2\,d\rho .
$$
由[固定低频段 (3)](decoder.md#结论)应用到 $f_t=p_t/u$，
$$
          \lim_{\delta\downarrow0}\liminf_{N\to\infty}
                \inf_{|\omega|\le\delta} M_N(0)=1 .               \tag{1}
$$
确实 $M_N(0)\ge(\int u|Z_N|\,d\rho)^2$。

对任意 $|z|+r<1$ 且 $r>0$，$|w|<1$，用以下概率向量读外角 $x$ 和子球内角 $y$ 的联合律，
$$
       \int f(x)g(y)\,d\Lambda_{z,r;w}
               =r^{-3}\int B_N f\, J_{z,r}(u_w g)\,d\rho .
$$
这是正核，因为 $J_{z,r}u_w=r^3u_{z+rw}$；各测试只须用有限分割定义。则
$$
 \boxed{\begin{aligned}
        \sup_{|w|\le b}|M_N(w)-M_N(0)|&\le C_b/N\qquad(0<b<1),\\
        \int|Q_N(x)-r^{-i\omega} Q_N(y)|^2
                              \,d\Lambda_{z,r;w}&\le C_{z,r,w}/N .
 \end{aligned}}                                                     \tag{2}
$$
第二行的常数对各参数在允许范围内的紧集统一，均与频率无关。故对每个固定充分小的非零 $\omega$，有不趋于零的一份有界读数，沿任一固定子球嵌入其相位差由半径唯一决定。底层概率在这项结论中随 $N$ 变动。

## 两种球心的平方损失

$B_N$ 的传递及 $Z_N$ 的传递只差各自积分区间的两个端段，故
$$
 \begin{aligned}
   &\int u_w\,|r^{-3}J_{z,r}^* B_N-B_N|\,d\rho\le2|\log r|/N,\\
   &\int u_w\,|r^{-3}J_{z,r}^* Z_N-r^{-i\omega}Z_N|\,d\rho
                                             \le2|\log r|/N.
 \end{aligned}
$$
这是直接把 $t$ 换为 $t+\log r$，只用 $\int u_w p_t=1$，也同时适用于把 $u_w$ 换成一。外角的边缘恰是 $u_{z+rw} B_N\,d\rho$。

展开平方，内角一项用第一份误差，交叉项用第二份，得到
$$
   \left|\int|Q_N(x)-r^{-i\omega}Q_N(y)|^2\,d\Lambda_{z,r;w}
             -M_N(z+rw)+M_N(w)\right|
                    \le6|\log r|/N .                              \tag{3}
$$
给两只固定球内点 $w,w'$，取 $r=\frac13(1-\max(|w|,|w'|))$，$z=w'-rw$。则 $|z|+r<1$。由平方非负得 $M_N(w)\le M_N(w')+6|\log r|/N$。互换两点即可，代回 (3) 得 (2)。

还可将 $w$ 依球体均匀测度作平均，得到
$$
 \begin{aligned}
       \left|\int B_N |Q_N|^2\,d\rho-M_N(0)\right|&\le C/N,\\
  r^{-3}\int B_N(x)\,d\rho(x)
            \int J_{z,r}(x,dy)\,|Q_N(x)-r^{-i\omega}Q_N(y)|^2
                                                      &\le C_{z,r}/N .
 \end{aligned}                                                     \tag{4}
$$
第一式用 $\int_{B_1} u_w\,dw/|B_1|=1$ 及 $|\log(1-|w|)|$ 的可积性，第二式再用 $|z+rw|\le |z|+r<1$。因此 (1) 中的重叠下界也适用于全角权 $B_N d\rho$。

当 $p_t$ 已作球心旋转平均，$B_N,Q_N$ 都是旋转不变的。此时 (2) 也允许在读内角或外角以前再做任意球心旋转，因为这不改所测的标量。本页未对一般移动球心的保球酉得到同一不变性，也没有断言两份不同角权一定有共同质量。
