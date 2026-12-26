# 三角形内部的辅助分布是解析密度

**研究推导，待复核。** 三维零场自由 XY 取 $\beta_\chi$ 和 W。内表为固定时间零、单位圆上互离三点 $Y=(y_1,y_2,y_3)$。将[Stieltjes 分布](../atlas/stieltjes.md)推到重心坐标，仍记为 $\nu$。坐标取 $\lambda_1,\lambda_2$，$\lambda_3=1-\lambda_1-\lambda_2$，三者非负组成闭单纯形 $T$。不把面积变换的行列式另留在核中。记
$$
       F(d)=\widehat S(d;Y)
          =\left\langle\nu,\frac1{r+\lambda\cdot d}\right\rangle,
             \qquad
       B(d)=-\frac1\pi\Im F_+(d),\qquad d\in\mathbb R^3 .
$$
$F_+$ 是全部虚部取正时的实边界。$B$ 与[逐角矩](../atlas/moment.md)所用的实时间读数相同，在这里是[没有面项的局部可积函数](poisson.md)。实磁分量任选。

## 结果

$\nu$ 在
$$
                        \lambda\in T^\circ,\qquad r>0
$$
有相对于 $d\lambda_1d\lambda_2dr$ 的实解析密度，和三个内点角度也联合实解析。在每个内部紧片上，取
$$
                   b=\Delta+3\kappa/2,\qquad
                   \kappa=\Delta-\tfrac12 ,
$$
则 $0<r\le1$ 时有
$$
       \boxed{\quad
              |\partial_r^l\partial_{\lambda,Y}^\gamma\nu(\lambda,r)|
               \le C^{1+l+|\gamma|}(l+|\gamma|)!\,r^{-b-l}.
       \quad}                                                        \tag{1}
$$
$\nu$ 作为 $r$ 的分布在 $r=0$ 邻域仍解析依赖于 $\lambda,Y$。对有界紧支光滑轮廓集内的 $\psi$ 及 $0<s\le1$，
$$
       \boxed{\quad
              |\langle \nu(\lambda,\cdot),\psi(\cdot/s)\rangle|
                                              \le C_\psi s^{1-b}.
       \quad}                                                        \tag{2}
$$
这里 $b<9/8$，尚不一概小于一。若另有 $b<1$，则在此内部片上穿过 $r=0$ 也只需局部可积函数。没有对 $\lambda$ 在三角形边上的部分作此断言。

特别地，[共形响应的源](../atlas/stieltjes.md#实际共形响应)
$$
               \partial_r(r\nu)-(1-\Delta)\nu
$$
在上述开域中也是解析函数。若在任一开片上能将它消去，就在整个连通内部消去。目前既未证明这项消失，也未处理可能的边界源。

## 以全部实边界作反演

有分布等式
$$
                 B(d)=\int\delta(r+\lambda\cdot d)\,d\nu(\lambda,r).
                                                                    \tag{3}
$$
右侧是记号，对 $d$ 先作超平面积分。可从[上侧边值的反演](../atlas/stieltjes.md#从类时跳跃反解)或直接由 $d+i\epsilon\mathbf1$ 的 Poisson 核得到。对紧支测试及有界 $r$，直线参数 $d\mapsto d+t\mathbf1$ 使核按通常的近似恒等收敛，任意固定阶参数导数也成立。远尾由同一文的[壳上估计](../atlas/stieltjes.md#无穷尾的含义)控制，因而可先截后送极限。此式只给实时间跳跃，不给正性。

固定一个充分大的整数 $N$。在单纯形内部有
$$
    \boxed{\quad
       \partial_r^N \nu(\lambda,r)
               =-\frac1{4\pi^2}
                   \int_{\mathbb R^3}
                     B(d)\,\delta^{(N+2)}(r+\lambda\cdot d)\,dd .
    \quad}                                                         \tag{4}
$$
先在分布上理解。用 Fourier 变换核 $e^{-i x\cdot\xi}$。由 (3)，在 $\tau\ne0$ 处
$$
                \widehat B(\tau\lambda)
                          =(2\pi)^2|\tau|^{-2}
                                            \widehat\nu(\lambda,-\tau),
$$
右边只对 $r$ 变换。确实 $\delta$ 作一维逆 Fourier 积分后，$\xi=\tau\lambda$ 的 Jacobian 为 $|\tau|^2$。因 $\nu$ 在 $\lambda$ 上紧支、在 $r$ 上温和，对任一离开 $\tau=0$ 的光滑紧支测试，上述变换由 Fourier 对偶成立。于是 (4) 右边在 $r$ 方向变换后等于
$$
                 -\frac{(i\tau)^{N+2}}{4\pi^2}\widehat B(-\tau\lambda)
                      =(i\tau)^N\widehat\nu(\lambda,\tau).
$$

说明去除 $\tau=0$ 截断时没有多项式歧义。将 $C_c^\infty(T^\circ\times\mathbb R)$ 测试记作 $h$，对 $\widehat B$ 所取的测试在 $\xi=-\tau\lambda$ 中是 $\widehat h(\lambda,-\tau)$ 乘常数及 $(i\tau)^{N+2}/|\tau|^2$。延零到其余方向后，靠近 $\xi=0$ 每次微分至多损失一个 $|\tau|$。取 $N$ 大于 $\widehat B$ 和 $\widehat\nu$ 所需的固定阶，删掉 $|\tau|\le\epsilon$ 的光滑截断便可去掉。反变换后，对 $B$ 的测试也就是
$$
               (-1)^{N+2}\int
                       \partial_r^{N+2}h(\lambda,-\lambda\cdot d)\,d\lambda .
$$
$d$ 大时它为 $O_h((1+|d|)^{-N-2})$。若三数之差均小于 $\max|d_j|$ 的小倍数，支撑为空，否则用一个 $\lambda$ 方向分部积分 $N+2$ 次即可。故 $N$ 再取充分大，利用实边界的多项式上盖，该配对也等于按 $d$ 的光滑壳截断极限。这样证明了 (4)。

## 超平面上的复半径

取 $\lambda$ 在任一内部紧片，写
$$
             x_j=\lambda_j d_j,\qquad y_\lambda=\sum_j\lambda_j y_j .
$$
在 $\sum_j x_j=-r$ 上，根的时间平方为
$$
   1-D+|a|^2=r+1-|y_\lambda|^2+|a-y_\lambda|^2,
                  \qquad d_j=D-2a\cdot y_j .
$$
因 $1-|y_\lambda|^2$ 有严格正下界，故即使 $r$ 取到一个小负数 $-r_0$，根仍离时间零有统一余量。先取 $-r_0\le r\le R_0$，$R_0$ 任意固定。

* 在 $x$ 的每个有界片，由[准确幂的复图](conormal.md#结论)，$B(x_j/\lambda_j)$ 在三个非零 $x_j$ 的相对小复邻域解析，$\lambda$ 和 $Y$ 也都有统一小复邻域。这里对虚部取它作为实解析函数的复延拓，即取 $F_+$ 的芽与共轭芽之差除以常数。上盖为
$$
             C\sum_{\pi}\prod_{j=1}^3
                      \max(1,|x_j|^{-\alpha_{\pi(j)}}),\qquad
                   (\alpha_1,\alpha_2,\alpha_3)
                           =(\Delta,\kappa,\kappa/2).                 \tag{5}
$$
* 在 $|x|$ 充分大时，两枚 $x_j$ 必须一正一负且绝对值都与 $|x|$ 同阶。故由[共同长位移](graze.md#一正一负的两条长边)，同样有固定的相对复半径，上盖为
$$
                C |x|^C \prod_j \max(1,|x_j|^{-\eta}),\quad
                               \Delta<\eta<1 .                     \tag{6}
$$
这里 $|x|$ 的门槛可依赖 $R_0$，多项式次数则可固定，因为当 $|x|>10(1+R_0)$ 时所需两枚的相对大小已有固定下界。

以上只在各 $x_j$ 非零处使用。其余集合在下列普通积分中为零测集。两个上盖均可沿每个不小的 $x_j$ 任意固定次求导，每次按 Cauchy 公式再付 $|x_j|^{-1}$ 和相应阶数常数。

## 去掉零以外的全部分布导数

先取 $r>0$。在 $x\ne0$ 上选光滑零次齐次分割 $\sum_j\chi_j(x)=1$，每份支在 $|x_j|\ge c|x|$。对 (4) 第 $j$ 份，沿 $x_j$ 分部积分 $N+2$ 次，再令 $x=r u$，得到
$$
 \begin{split}
       \partial_r^N\nu(\lambda,r)
          =\frac{(-1)^{N+3}r^{-N}}
                        {4\pi^2\lambda_1\lambda_2\lambda_3}
            \sum_j \int_{\sum u_l=-1}
                \partial_{u_j}^{N+2}
                  \left[\chi_j(u)\, B\big((r u_l/\lambda_l)_l\big)\right]
                                     \prod_{l\ne j}du_l .
 \end{split}                                                       \tag{7}
$$
先在自由坐标上求导，再令 $u_j=-1-\sum_{l\ne j}u_l$。分部积分可以先在有界 $d$ 上做，只对纵向变量 $x_j$ 求导。另两枚变量等于零处不用分部积分，在它们的补集上操作再用 (5)、(6) 的可积性即可。大盒截断上的导数每次也产生 $O(|x|^{-1})$ 因子。因此取 $N$ 足够大可消去无穷远的截断。若用 $x$ 的大盒截断代替 $d$ 的截断，上一节末的 $\lambda$ 分部积分仍成立，因为固定阶的 $\lambda$ 导数有共同上界。

因超平面及分割现在均与 $r,\lambda,Y$ 无关，(7) 在三组参数上解析。具体地，$r$ 的复扰动用 $c r$，$\lambda,Y$ 用固定小半径。在 $|x|\asymp T$ 的壳，$x_j$ 方向导数给 $C_N T^{-N-2}$，另两变量的积分在 $T\le 1$ 时由 (5) 给 $C T^{2-b}$，$T$ 很大时由 (6) 给 $C T^{2+C}$。这些估计在复扰动后仍有效。由于 $T\ge c r$，按二倍壳求和即有
$$
               |\partial_r^N\nu|\le C_N r^{-N-b}
                                \qquad(0<r\le1) .                    \tag{8}
$$
这先证明了高阶导数的联合解析性。单凭这些导数，低阶原函数仍可能带有不解析的 $\lambda$ 系数。

## 穿过零的分布控制

先对 (4) 的右边在 $r$ 上用支在 $(-r_0,R_0)$ 的测试配对，仍作 $x_j=\lambda_j d_j$。在 $|x|$ 有界的部分，用只依赖 $x$ 的截断，把 $\delta$ 的全部导数给 $r$ 测试。这样 $\lambda,Y$ 只进入 $B$ 及 Jacobian，由 (5) 和支撑条件可在统一小复邻域内积分。大的 $|x|$ 上仍对 $\chi_j$ 各份沿 $x_j$ 分部积分，保持实 $r$，由 (6) 收敛。故 $\partial_r^N\nu$ 在整个这个区间作为分布解析依赖 $\lambda,Y$，并且只有固定阶的测试半范数代价。

由于 $\nu$ 支在 $r\ge0$，取从负半轴起、在负半轴为零的 $N$ 次原函数就唯一恢复 $\nu$。因此 $\nu$ 在该区间作为分布同样解析依赖 $\lambda,Y$。在任何正 $r$ 小段，(7) 的联合解析原函数与 $\nu$ 的差是次数小于 $N$ 的多项式。用 $N$ 个固定的紧支测试恢复其系数，这些系数也解析。于是 $\nu$ 在 $r>0$ 是联合解析密度。由 (8) 从固定正处向零积分，先沿实段，再在半径 $c r$ 复盘内积分，即得 $|\nu|\le C r^{-b}$，再用 Cauchy 公式得 (1)。

最后对 $\partial_r^N\nu$ 取形如 $\psi(r/s)$ 的测试。$|x|\lesssim s$ 时用 (5)，体积及奇异幂付 $C s^{3-b}$，测试的 $N+2$ 阶导数付 $C s^{-N-2}$。在 $|x|\asymp T\gg s$ 时依前一节的壳估计，每壳至多 $C s T^{-N-b}$，很大的壳改为 $C s T^{C-N}$。这里的 $s$ 来自 $r$ 积分。近远间过渡截断的每个导数至多 $C/T$。故合计为 $O(s^{1-b-N})$。对指定 $\psi$，可取一个紧支光滑轮廓，其第 $N$ 阶导数在非负轴上等于 $\psi$，从右积分后仅在负半轴截断即可。用此轮廓就得到 (2)。若 $b<1$，(1) 给出的普通函数和 (2) 的分布在零附近差一个点支撑分布，(2) 使该差为零。
