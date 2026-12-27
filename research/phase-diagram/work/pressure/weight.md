# 真键的加权指数矩与角矩导数

研究推导，待复核。取三维最近邻铁磁单位球面，任意固定有限 $N\ge2$，逆温在正紧集。沿用[同温盒和 (1)](leverage.md)的零场偶周期极限 $\pi$ 和 $m_*=0$。取任意有限支撑实表 $t$，$W(t)=\sum_e t_e(E_e-\pi E_e)$，则
$$
       \boxed{\quad
        \log\pi e^{W(t)}\le C (u^2+u^3),
                          \qquad u=\|t\|_{9/7}.
         \quad}                                                      \tag{1}
$$
范数在无向边的计数测度上取。对真键的任意固定长度平衡角词 $P$，设 $C_0=\pi P>0,\ L=1+\log(1/C_0)$，则
$$
      \boxed{\qquad
          \left(\sum_e |\partial_{J_e}\log C|^{9/2}\right)^{2/9}
                         \le C_{|P|} L^{2/3}.
              \qquad}                                               \tag{2}
$$
两式都适用于指定的 $\beta_*$。同温度二阶差商有限处另有[二范数估计](gradient.md#共同的压强模)。

## 一条实线段上的熵

先设 $\|t\|_\infty\le c_0$，使所有改动后的真键有统一正下界。记 $p(s)=\log\pi e^{sW(t)}$，$\nu_s=e^{sW(t)-p(s)}\pi$，$D(s)=s p'(s)-p(s)$。对任意实表 $a$，由[位移高斯支配和熵变分 (3)](leverage.md#熵为常数量级的真实扰动)的同一证明，
$$
        \nu_s X_a^2\le C(1+D(s))\,a^{\mathsf T}(-\Delta)^{-1}a
                    \le C'(1+D(s))\,\|a\|_{6/5}^2 .
$$
最后用三维格点 Sobolev 的对偶，即对有限支撑 $w$ 将 $2a\cdot w-\|\nabla w\|_2^2$ 取上确界。此处 Sobolev 也可将格点值在单位立方体作三线性插值后用连续版本，每胞顶点数固定，六次范数等价，梯度平方由棱差平方控制。
在 $s\in[0,1]$ 上对 $\nu_s$ 用[任意辅助权 (1)](radius.md#高斯半径上的零场能量界)，只取 $t_e\ne0$ 的边及 $d_e=|t_e|^{15/14}$。于是
$$
      p''(s)\le C (1+D(s))^{1/3}\|d\|_{6/5}^{2/3}
                                \sum_e t_e^2 d_e^{-2/3}
                = C (1+D(s))^{1/3} u^2 .
$$
这里均先作有限图极限，$d$ 固定。用 $D'(s)=s p''(s)$，得 $(1+D(s))^{2/3}\le 1+C s^2u^2$。再积分 $p''(s)\lesssim u^2(1+s u)$ 得 (1)。去掉对最大元的限制时，所有 $|t_e|>c_0$ 的项改用 $2\sum |t_e|\lesssim\sum t_e^2\le u^2$ 即可。

同理，在[盒和版 (1)](leverage.md)用任意熵的 $G^\nu(a,a)\lesssim(1+D)G(a,a)$ 于 $a\ge0$，舍去最小值中的第一项，得到
$$
         \log\pi e^{t F}\le C\left[(t L_*)^2+|tL_*|^3\right],
                 \qquad L_*=v^{2/3}x^{1/6}.
$$
所以单用 $R^2 X_R^{1/6}$ 这一尺度时，[二荷纪录的未归一复窗](../targetclock/plate.md#结论)仍可取任意固定大常数。这里只给分子上界，归一化的复分母仍取小常数。

## 带有指定角词的计数

按[泊松观测](tilt.md#让观测后的一阶矩保持有界)，给定自旋取独立 $k_e\sim\operatorname{Pois}(\beta(1+E_e))$。无源计数律记为 $\mathbb P$，乘 $P/C_0$ 后的计数律记为 $\mathbb Q$。后者是正概率且密度至多 $1/C_0$，每个计数均值至多 $C_{|P|}$。对 $\|t\|_{9/7}=1$ 及 $\tau=L^{1/3}$，将 $|\tau t_e|>1$ 的边单独提出，这部分的 $|t_e|$ 之和至多 $\tau\sum t_e^2\le\tau$。对其余边，按条件泊松指数矩并用 (1)，
$$
  \log\mathbb E_{\mathbb P}\exp\Big(\pm\tau\sum_e t_e
           (k_e-\mathbb E_{\mathbb P} k_e)\Big)
        \le C\tau^2\sum_e t_e^2+C(\tau^2+\tau^3).
$$
两种符号用熵变分，除以 $\tau$ 得 $C L^{2/3}$。又 $\mathbb E_{\mathbb Q} k_e-\mathbb E_{\mathbb P} k_e=\beta\partial_{J_e}\log C$，按任意有限表对偶得到 (2)。
