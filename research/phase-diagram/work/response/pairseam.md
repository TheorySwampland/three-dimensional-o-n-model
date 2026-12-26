# 真实竖键响应的单层高斯表示

研究推导，待复核。沿用[切面上的体温度导数](../pressure/kinetic.md)的无限柱，横截面 $B$ 为偶周期，面积 $A$，球面维数参数 $N\ge2$。先固定截面，允许层内键强与竖键的 $\beta>0$ 不同。本文 $\partial_\beta$ 只动竖键。沿第一内轴加齐次实场 $h$，每点压强、磁化及竖直一键均值记为 $p_B(h),M_B(h),e_B(h)$。各层内点等价，
$$
  P_B(h)=p_B(h)-p_B(0),\qquad d_B(h)=e_B(h)-e_B(0)=\partial_\beta P_B(h).
$$

## 结论

取相邻两层的真实自旋列 $X,Y\in\mathbb R^{NA}$，外加独立标准高斯 $\xi$。对任意实数 $u$ 令
$$
      a=\sqrt\beta\,e^{-u},\quad b=\sqrt\beta\,e^u,\quad
                        Z=aX+bY+\xi.
$$
符号 $\mathbb E_h$ 包括真实柱律和噪声，$m_{h,a}(z)=a\,\mathbb E_h[X\mid Z=z]$，$m_{h,b}$ 对应 $bY$。有整条实线上的精确恒等式
$$
 \boxed{\qquad
  \frac1A\int_{\mathbb R}\mathbb E_h
         |m_{h,a}(Z)-m_{0,a}(Z)|^2\,du
                           = hM_B(h)-P_B(h) .
 \qquad}                                                             \tag{1}
$$
将 $a$ 换成 $b$ 也成立。

记 $q_h(z,u)$ 为 $Z$ 相对于标准高斯的密度。取紧支撑 $C^1$ 函数 $\theta$，$\int_{\mathbb R}\theta=1$。设 $\mathcal L=\Delta_z-z\cdot\nabla_z$，用下文 (5) 的零场两侧因子定义
$$
 W_0=\tfrac12\log\frac{f_{0,b}}{f_{0,a}},\qquad
 V_\theta(z,u)=-2\theta(u)\frac{\mathcal L\sqrt{q_0}}{\sqrt{q_0}}
                                    +\theta'(u)W_0 .
$$
只读这一个加噪层的零场函数，令
$$
                  J_\theta(h)=\frac1A\int_{\mathbb R}
                              \mathbb E_h V_\theta(Z,u)\,du .
$$
则
$$
 \boxed{\qquad
  \left|\beta d_B(h)-J_\theta(h)+J_\theta(0)\right|
                       \le\|\theta\|_\infty [hM_B(h)-P_B(h)] .
 \qquad}                                                             \tag{2}
$$
令 $\chi_B=\partial_h^2 p_B(0)$ 是单分量柱磁化率。于是
$$
        \left|\beta\partial_\beta\chi_B-J_\theta''(0)\right|
                                      \le\|\theta\|_\infty\chi_B .     \tag{3}
$$
这三式比较真实模型，不要求代理边强的导数单调。选取较宽的固定权可减小右端常数，相应测试函数也会变化。

## 两侧传递因子

写 $\sigma$ 为一层单位自旋的乘积先验，$U_h(x)$ 为层内作用与场项的指数。层转移算子为
$$
        U_h(x)^{1/2}e^{\beta x\cdot y}U_h(y)^{1/2}.
$$
令 $\lambda_h,\psi_h$ 为最大本征值与二范数为一的严格正本征函数，
$$
       F_h(x)=\lambda_h^{-1/2}U_h(x)^{1/2}\psi_h(x).
$$
于是 $A p_B(h)=\log\lambda_h$，相邻层联合律为 $F_h(x)e^{\beta x\cdot y}F_h(y)d\sigma(x)d\sigma(y)$。$X$ 的边缘律为 $\psi_h^2 d\sigma$。给定一层 $Y=y$ 时，$X$ 的归一化分母为
$$
          C_h(y)=\int F_h(x)e^{\beta x\cdot y}\,d\sigma(x)
                              =\lambda_h F_h(y)/U_h(y).
$$
因此一次转移的条件相对熵为
$$
   \mathbb E_h\left[\log\frac{F_h(X)}{F_0(X)}
               -\log\frac{C_h(Y)}{C_0(Y)}\right]
                               = A[hM_B(h)-P_B(h)] .                 \tag{4}
$$

对 $c>0$ 定义
$$
         f_{h,c}(z)=\int F_h(x)
                \exp\{c z\cdot x-A c^2/2\}\,d\sigma(x).
$$
因 $ab=\beta$、$|X|^2=|Y|^2=A$，高斯密度给
$$
     q_h=f_{h,a}f_{h,b},\qquad X\perp Y\mid Z,\qquad
          m_{h,c}=\nabla\log f_{h,c}\quad(c=a,b).                     \tag{5}
$$
特别地 $\mathbb E_h[m_{h,a}\cdot m_{h,b}]=\beta A e_B(h)$。

## 相对熵的连续分配

以下 $\nabla$ 用 $z$，$\operatorname{div}_\gamma=\operatorname{div}-z\cdot$ 为标准高斯下的散度。记
$$
 V_h=\tfrac12\log q_h,\qquad W_h=\tfrac12\log(f_{h,b}/f_{h,a}),
              \qquad v_h=\nabla V_h,\qquad w_h=\nabla W_h .
$$
逐指数项有 $\partial_u f_{h,a}=\mathcal L f_{h,a}$、$\partial_u f_{h,b}=-\mathcal L f_{h,b}$，故
$$
 \begin{aligned}
    \partial_u q_h&=-2\operatorname{div}_\gamma(q_h w_h),\\
    \partial_u W_h&=-\mathcal L V_h-|v_h|^2-|w_h|^2 .
 \end{aligned}                                                       \tag{6}
$$
取 $R=\log(f_{h,a}/f_{0,a})$。由 $\partial_u R=\mathcal L R+(m_{h,a}+m_{0,a})\cdot\nabla R$ 和 (6)，
$$
  \frac{d}{du}\mathbb E_h R(Z,u)
      =\mathbb E_h[(\partial_u+2w_h\cdot\nabla) R]
      =-\mathbb E_h|\nabla R|^2 .
$$
积分端点可在同一对 $(X,Y)$ 和同一噪声上读取。$u\to+\infty$ 时 $aZ\to\beta Y$，故 $R\to\log(C_h(Y)/C_0(Y))$。$u\to-\infty$ 时 $Z/a\to X$，$f_{0,a}$ 中的归一化积分测度集中于 $X$，因为极限指数 $X\cdot x$ 在乘积球面上有唯一最大点 $x=X$。故 $R\to\log(F_h(X)/F_0(X))$。$R$ 由紧空间上 $\log(F_h/F_0)$ 的上、下界夹住，故可取期望极限。代入 (4) 得 (1)。所有内部微分、分部积分均在固定截面上进行，$u$ 在紧区间时指数增长至多为 $e^{C(1+|z|)}$，对数因子的各阶 $z$ 导数有界。

## 消去两份后验的一阶变化

从 (5) 出发，
$$
 \beta A e_B(h)=\mathbb E_h[|v_h|^2-|w_h|^2].
$$
把两个平方分别在 $v_0,w_0$ 处展开。第一项的线性部分由高斯分部积分给 $2\mathbb E_h[v_0\cdot v_h]=-\mathbb E_h\mathcal L V_0$。第二项取 $W_0$ 的期望用 (6)，有
$$
   2\mathbb E_h[w_0\cdot w_h]=
            \frac{d}{du}\mathbb E_h W_0-\mathbb E_h\partial_u W_0 .
$$
因而
$$
 \begin{aligned}
  \beta A e_B(h)
     &=-2\mathbb E_h\frac{\mathcal L\sqrt{q_0}}{\sqrt{q_0}}
             -\frac{d}{du}\mathbb E_h W_0+\mathbb E_h\mathcal R,\\
  \mathcal R
     &=|v_h-v_0|^2-|w_h-w_0|^2
        =(m_{h,a}-m_{0,a})\cdot(m_{h,b}-m_{0,b}).
 \end{aligned}                                                       \tag{7}
$$
这里 $\partial_u W_0$ 按 (6) 的第二行消去，故只剩零场密度和一个全导数。还可直接读为
$$
  -2\frac{\mathcal L\sqrt{q_0}}{\sqrt{q_0}}
       =2 z\cdot v_0+2|w_0|^2-A(a^2+b^2),
$$
因为 $\Delta_z f_{0,c}=A c^2 f_{0,c}$。这不需要零场模型的温度导数。

乘 $\theta$ 积分，用 (1) 和 Cauchy 得
$$
               \int_{\mathbb R}\mathbb E_h|\mathcal R|\,du
                                  \le A[hM_B(h)-P_B(h)] .
$$
扣去零场式即得 (2)，因为 $h=0$ 时余项为零。在固定横截面最大本征值简单孤立，场与竖键强度的实参数微分可交换。$J_\theta$ 关于 $h$ 为偶函数，故以 $h^2/2$ 除 (2) 后送 $h\to0$ 得 (3)。若把参考场 $0$ 换为任一实数 $g$，同一证明将 (1)、(2) 的熵项换为 $(h-g)M_B(h)-p_B(h)+p_B(g)$。

## 体极限中所缺的符号

在各向同性点，固定 $h>0$ 后令横截面边长趋于无穷。按[真实竖键的体极限](../pressure/kinetic.md#层上的两个算子)，$d_B(h)\to d(\beta,h)$，$hM_B(h)-P_B(h)\to hM(h)-P(h)\le P(h)$。故[同一长键检验](criterion.md)中，短键读数 $\beta d$ 可换为 $J_\theta(h)-J_\theta(0)$ 的大截面下极限，损失至多 $\|\theta\|_\infty P$。这个下极限只用每个有限截面上定义的零场函数，不假定它们的逐构形极限存在。在有序相固定内点，$P(h)\sim m h$，熵项为 $o(h)$。由[有序分支的实际温度导数](distance.md#有序分支上所有长键的实际场响应)，
$$
     \lim_{h\downarrow0}\limsup_{B\uparrow\mathbb Z^2}
       \left|\frac{J_\theta(h)-J_\theta(0)}h
                       -\frac{\beta}{3}m'(\beta)\right|=0 .
$$
此处 $m'$ 对全部三方向同时求导。尚缺这个单层测试偏移的单侧下界，(1) 自身只控制两侧后验变化的平方项。
