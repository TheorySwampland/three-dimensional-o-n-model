# 单层分离点对中近零极限的迹类正则性

**原格推导，待复核。** 沿用[分离点对](annular.md)中 $B_R$ 有界的近零列及连续极限 $f$。以 $H^t$ 表 $\mathbb R^2$ 上普通的非齐次二阶 Sobolev 空间，$s=1/2$。由[平面谱 (4)](annular.md#平面谱)，$\mathcal H\subset H^{-s}$。本页给出
$$
  \boxed{\quad
        f=\sum_j h_j\otimes k_j,\qquad
        \sum_j\|h_j\|_{\mathcal H}\|k_j\|_{\mathcal H}<\infty .
        \quad}                                                       \tag{1}
$$
分解的每一项两腿位于固定分离的方块内，允许有限多种这样的方块对。换言之，按两腿之间的算子看，$f$ 是迹类的。该结论比 Hilbert 张量积的二阶控制强，后者一般不足以将[改变两组距离](gap.md)用到碰到切口的系数。

## 局部化与切口

先给出两个关于 $\mathcal H$ 的细节。令 $b_0=b$ 于 $|\xi|\ge1$，在单位频率盘内把 $b_0$ 置一。对支撑落在固定紧集的分布，按 $b_0$ 与按 $b$ 计算的范数等价。事实上 $(1+|\xi|)^{-2s}\lesssim b_0$，在低频上用紧支光滑截断乘指数作测试，$\sup_{|\xi|\le1}|\widehat h(\xi)|\lesssim\|h\|_{H^{-s}}$，而 $b$ 在该盘可积。对任意紧支光滑截断，乘以该截断在 $\mathcal H$ 上有界。确实由[频率导数 (5)](annular.md#平面谱)，
$$
        b_0(\xi+\zeta)\lesssim b_0(\xi)
                                \qquad(|\zeta|\le(1+|\xi|)/4).
$$
其余情形比值至多 $C(1+|\zeta|)^{2s}$，用 Fourier 卷积的快降即可。对一般输入先用 $b_0\lesssim b$，对截断后的紧支输出再用低频论证。

对固定紧集内的 $h$，选任一坐标 $i$ 和有界区间 $J$。有
$$
           \int_J \|\mathbf1_{\{x_i<u\}} h\|_{\mathcal H}^2\,du
                                      \le C_J\|h\|_{\mathcal H}^2 .  \tag{2}
$$
先取光滑输入，给 $t\mapsto\mathbf1_{\{t>0\}}$ 乘紧支截断得到 $g(t)$，使 $g(u-x_i)$ 在所用区间和紧集上不变。对所有实 $u$ 作 Parseval，左端换成 $b_0$ 范数后的上界为常数乘
$$
      \int|\widehat h(\xi)|^2
          \int|\widehat g(\zeta)|^2 b_0(\xi-\zeta e_i)\,d\zeta\,d\xi .
$$
其中 $\zeta$ 一维，$|\widehat g(\zeta)|\lesssim(1+|\zeta|)^{-1}$。内积分在小位移范围至多 $C b_0(\xi)$，在其余范围至多 $C/(1+|\xi|)\lesssim b_0(\xi)$。对紧支输出再用范数等价。以紧支卷积近似一般 $h$，由 (2) 得到几乎每个 $u$ 处的截断，作为分布在两开半平面内分别为 $h$ 与零。没有可能的边界歧义。事实上 $\mathcal H$ 内不含支在直线上的非零紧支分布。对任意光滑测试乘以宽 $\epsilon$ 的平滑条带截断，所得 $L^2,H^1$ 范数分别为 $O(\epsilon^{1/2}),O(\epsilon^{-1/2})$，插值得 $H^{1/2}$ 范数有界。因普通二阶范数趋零，在 $H^{1/2}$ 弱趋零。因此任何支在该直线上的 $H^{-1/2}$ 分布均消去原测试。上式也适用于反方向截断和两个变量各自取一张切口。

## 四点余核给予的额外正则性

写 $H^{t,t}=H^t\otimes H^t$。设 $\chi_1,\chi_2$ 为支撑块相距严格正数的紧支光滑截断。由[连续四点余核 (7)](annular.md#四点余核的紧性)，
$$
             (\chi_1\otimes\chi_2) U f\in H^{s+\gamma,s+\gamma}
                                  \qquad(1/2<\gamma<2-2s=1).            \tag{3}
$$
输入端也可在 $f$ 支撑上补一个离开对角线的光滑截断。确实在 (7) 每一输入腿将 $H^{-s}$ 换成普通 $L^2$，支付 $(N_a/d(a))^s$。输出腿取 $H^{s+\gamma}$，支付 $(N_a/d(a))^{s+\gamma}$。每个近对恰有一入一出，余下的长度因子为 $d_i^{2-2s-\gamma}$，其幂严格为正，可吸收 $d_*^{-\epsilon}$。频率端可取每个 $N_a^{-4}$ 的节省而后求和。

## 在不接触对角的矩形内取逆

以 $\varphi$ 为在原点邻域取一的紧支光滑函数，用 Fourier 乘子
$$
                        B(\xi)=\frac{1-\varphi(\xi)}{b(\xi)} .
$$
它从 $H^t$ 到 $H^{t-2s}$ 有界。并且 $|\partial^\alpha B(\xi)|\lesssim_\alpha (1+|\xi|)^{2s-|\alpha|}$，由[平面谱 (4)、(5)](annular.md#平面谱)及混合导数界直接得到。故其卷积核在离开原点的闭集上光滑，各阶导数在无穷远处快降。具体地，对核的任一阶导数，在频率变量按远离零的物理分量方向分部积分充分多次，所得频率乘子绝对可积，截断误差也趋零。

取 $\theta_1,\theta_2$ 分别支在 $\chi_1,\chi_2$ 等于一的开集内，两者仍为紧支光滑截断。对每条腿有
$$
          \theta_i B(D)\chi_i A_\infty=\theta_i+S_i,
                        \qquad S_i:\mathcal H\to H^M
                        \quad\text{有界，对任意固定 }M .
                                                                    \tag{4}
$$
输出都支在 $\operatorname{supp}\theta_i$。事实上误差为
$-\theta_i\varphi(D)-\theta_i B(D)(1-\chi_i) A_\infty$。前项用低频截断，后项因两个截断相距正数，用上述核的导数和远距界，得在每个输出位置只需把 $A_\infty h$ 同一族有界的 Schwartz 测试配对。这一费用由 $\|h\|_{\mathcal H}$ 控制，因为测试的 $\mathcal H$ 范数一致有界。

在[近零方程 (8)](annular.md#近零列保留全部范数)两边先乘 $\chi_1\otimes\chi_2$，再分别施行 $\theta_i B(D)$。由 (3)、(4)，
$$
   (\theta_1\otimes\theta_2) f
      =g-(S_1\otimes\theta_2+\theta_1\otimes S_2+S_1\otimes S_2)f,
              \qquad g\in H^{\gamma-s,\gamma-s}.                  \tag{5}
$$
为得到 (1)，下面在真实 $\mathcal H$ 范数中同时利用两条腿的逆乘子。

## 保留真实乘子的一半

对紧支输入 $v\in H^{s+\gamma}$，映射 $T_i:v\mapsto\theta_i B(D)v$ 到 $\mathcal H$ 满足
$$
             \|T_i v\|_{\mathcal H}^2
                \lesssim\int \frac{|1-\varphi(\xi)|^2}{b(\xi)}
                                            |\widehat v(\xi)|^2\,d\xi
                \lesssim\|v\|_{H^s}^2 .                              \tag{6}
$$
先把输入放在固定较大方块上周期化。周期化在此处从紧支 $H^{s+\gamma}$ 到同阶周期 Sobolev 空间有界，理由是补一个在支撑上为一的紧支光滑截断，再用 Fourier 卷积。其加权核由 $C_N(1+|k-\xi|)^{-N}$ 控制，在格频和连续频率两端用行列和。还原时乘另一枚固定紧支光滑截断 $\psi$，同样的卷积论证给同阶反向界。

对 (3) 左端的两个变量同时周期化，按各自频率长度加一取二进档 $2^j,2^k$。应用 (6)，先乘 $\psi$ 还原再作用两个 $T_i$，第 $(j,k)$ 档输出的 $\mathcal H\otimes\mathcal H$ 范数至多为 $C 2^{-\gamma(j+k)}$。这档的秩至多 $C 2^{2\min(j,k)}$，因为作用前每一侧的 Fourier 模式只有相应多个。故每档奇异值之和至多
$$
                           C 2^{\min(j,k)-\gamma(j+k)} .
$$
因 $\gamma>1/2$，对全部档求和收敛。这给出 (5) 中 $g$ 的 (1) 型分解，支撑由两个输出截断保证。若只用一条腿估计秩，所需的 $\gamma>1$ 在这里不可取。

$S_i$ 到 $\mathcal H$ 为 Hilbert–Schmidt，因为它有任意阶紧支输出，按同一个周期基论证即可。故 (5) 右侧其余各项也满足 (1)。具体地，在作用 $S_i$ 的变量取单位正交基写成 $\sum e_j\otimes v_j$，分别作用后，两侧范数乘积之和由 Cauchy 得到。

取足够细的有限光滑分割，在 $f$ 支撑上只保留两块分离的矩形，即证 (1)。每项均可在对应支撑的固定小邻域内用光滑紧支函数替换，使之在 (1) 的范数下得到任意精确的有限和逼近，理由仍为紧支卷积在 $\mathcal H$ 中强收敛。特别地，对几乎每对切口 $u<v$，若以 $f_{uv}$ 表第一腿取 $x_i<u$、第二腿取 $y_i>v$ 的截断，则 (2) 和 (1) 保证 $f_{uv}$ 在同一迹类范数下由相应截断的光滑乘积和逼近。可先选误差可和的光滑逼近列，对每个乘积用 (2) 对两切口独立积分，再按 Tonelli 得到这一断言。
