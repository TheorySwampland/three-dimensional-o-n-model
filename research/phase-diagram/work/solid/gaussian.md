# 同时在每条键上读取带高斯噪声的真实净流

研究推导，待复核。续[时钟标记](clockmark.md)。三维最近邻零场 XY 的厚方环上，可以先读完全部桥半径，再在每一条键上以正精度读净流，绕孔奇偶仍有固定的判别错误下界。精度可取不随尺度改变的单键时钟函数，在每个内紧区间有正下界。若强制所有键精度相同，下面的证明损失一个对数因子。用到的两个比较适用于任意有限图和任意实相位。

## 结论

在有限无自环图上取 $a\le J_e\le B$，$a>0$。取真空有向 Taylor 流，实际整数净数为 $I$，与之联合的全图桥时钟为 $u$，单边先验 $\rho_{J_e}$，见[完整半径](holonomy.md#完整半径)。记
$$
       X=e^{\mathrm i A\cdot I},\qquad
       D_J=\mathbb E X=Z_J(A)/Z_J(0),\qquad
       D_u=\mathbb E[X\mid u].
$$
$A$ 为任意实边相位。给出整图 $u$ 及全部键上的
$$
         Y_e=\sqrt{s_e}\, I_e+Z_e ,
$$
$Z_e$ 为独立标准实高斯，独立于原取样。用 $\mathcal R=(u,Y)$ 表示记录。所有时钟可换为所有桥的完整半径路径。以下各常数只依赖 $a,B$。

存在 $0<f(u)\le1$，在 $0<u<1$ 连续，对所有充分小的 $\lambda>0$ 有
$$
 \boxed{\quad
         s_e=\lambda f(u_e)\qquad\Longrightarrow\qquad
         \mathbb E|\mathbb E[X\mid\mathcal R]|^m
                      \le D_{J-C\lambda}^m
                           \qquad(1\le m\le1+c\lambda).
         \quad}                                                     \tag{1}
$$
右边将所有原强度统一减去 $C\lambda$。对相同精度有另一结论。$V$ 为全图边数，$M\ge2$ 为整数，$s\ge0$，
$$
 \boxed{\quad
       s_e=s\qquad\Longrightarrow\qquad
        \mathbb E|\mathbb E[X\mid\mathcal R]|
                 \le D_{J\exp(-Ms/2)}
                         + C V s\exp(-c M\log M) .
       \quad}                                                       \tag{2}
$$

于是固定 $\beta>\beta_\chi$，在[厚方环奇通量](../secondaxis/annulus.md#结论和输入)的正下密度二进尺度上，$X=(-1)^W$ 是真空净流绕孔奇偶。对 $\beta$ 所允许的充分小固定 $\lambda>0$，无论采用 (1) 的精度或相同精度
$$
                  s=\lambda\frac{\log\log r}{\log r},
$$
任何依 $\mathcal R$ 的判断都有固定正的错误下界。由 (2) 取 $M=\lceil C'\log r/\log\log r\rceil$ 使第二项为 $o(1)$，两处右端的温度参数仍至少为 $\beta_\chi$。再用最小误判概率为 $(1-\mathbb E|\mathbb E[X\mid\mathcal R]|)/2$。这里只在原模型与厚环的比较中用到 $\beta_\chi$，未假设有无开温带。

## 整数高斯流的实偏移

固定一张 $0<v_e<1$ 的表。取权
$$
   \mathbf1_{\{\partial n=q\}}\exp(h\cdot n)\prod_e v_e^{n_e^2},
           \qquad h\in\mathbb R^E,
$$
$q$ 为任意可行整数散度。则
$$
 \boxed{\qquad
         |\mathbb E_{q,h,v} e^{\mathrm i A\cdot n}|
                \le D_v(A):=\mathbb E_{0,0,v} e^{\mathrm i A\cdot n}.
       \qquad}                                                      \tag{3}
$$
减去任意一张固定散度为 $q$ 的整数表，配方后只会改变实偏移和一个模一因子，故设 $q=0$。

在无实偏移的无源律取独立 $n,n'$，记 $\sigma=n+n',\xi=n-n'$。给定两列共同逐键奇偶表后，两列独立同律且对称。写
$$
 \begin{aligned}
    U&=\mathbb E[\cos(A\cdot\sigma/2)\cosh(h\cdot\sigma/2)
                                           \mid\text{奇偶表}],\\
    V'&=\mathbb E[\sin(A\cdot\sigma/2)\sinh(h\cdot\sigma/2)
                                           \mid\text{奇偶表}].
 \end{aligned}
$$
由条件独立和对称，
$$
 \begin{aligned}
       \mathbb E e^{(h+\mathrm i A)\cdot n}
                    &=\mathbb E(U+\mathrm i V')^2,\\
       \mathbb E e^{h\cdot n}\,\mathbb E e^{\mathrm i A\cdot n'}
                    &=\mathbb E(U^2+(V')^2).
 \end{aligned}
$$
第二行把 $\sigma,\xi$ 的相位取成相反符号。三角不等式即得 (3)。所有级数绝对收敛。

给出 $u,Y$ 后，配方得到 $v_e=u_e e^{-s_e/2}$，$h_e=\sqrt{s_e}Y_e$。即使另外在一组选于观察 $Y$ 之前的键 $T$ 上读两向全部次数，只要选择条件于 $u$ 后独立于净流，余图仍是这种整数高斯流，只须改用已知散度。因此 (3) 给
$$
          |\mathbb E[X\mid u,Y,T,\text{所读次数}]|
                                          \le D_{v,-T}(A).          \tag{4}
$$
$D_{v,-T}$ 在 $T$ 外以 $v$ 计算，$T$ 上删除。

## 统一精度的比较

先取 $s_e=s$，$T=\varnothing$。用 $Z_u(0)$ 表整数高斯流的无源配分。以独立先验 $\prod\rho_{J_e}$ 乘 $Z_v(0)$ 后归一，所得时钟律满足格条件，见[整数高斯流的两个平方公式](../xy/cable.md#整数高斯流的两个平方公式)。而实际时钟律 $P_J$ 与它的密度比正比于 $Z_u(0)/Z_v(0)$，随 $u_e$ 不减。确实对 $\log u_e$ 求导得到 $u,v$ 两表的 $n_e^2$ 均值之差，非负性用同一格条件的混合导数及对角方差。因 $D_v$ 递减，
$$
           \mathbb E_{P_J} D_v\le D_{J,s},
$$
其中 $D_{J,s}$ 是普通物理真空流按 $\exp(-s\sum I_e^2/2)$ 乘权再归一时的 $X$ 均值。等价地各边角核先卷积独立方差 $s$ 的高斯实相位。此式由先验的单边 Fourier 矩即可核对。

在这个共同卷积后的真空律取两份物理流，记无向合计重数 $k$。两列定向的净数记为 $\sigma,\xi$，分别是两份物理流净数的和及差。给定 $k$ 后，因
$\exp[-s(|I|^2+|I'|^2)/2]=\exp[-s(|\sigma|^2+|\xi|^2)/4]$，两列仍独立同律。令
$$
                  b_e(k)=\mathbb E[\sigma_e e^{\mathrm i A\cdot\sigma/2}
                                                   \mid k].
$$
这是纯虚数。微分得
$$
       2\partial_s D_{J,s}=\mathbb E\sum_e |b_e(k)|^2,\qquad
          -\sum_e J_e\partial_{J_e} D_{J,s}
                        =\mathbb E\sum_e |b_e(k)|^2/k_e .            \tag{5}
$$
$k_e=0$ 项取零。第一式是把 $I_e^2-(I'_e)^2=\sigma_e\xi_e$ 放进两份期望。第二式用两份无向计数差等于每个编号处两列方向符号乘积之和。按同键编号可交换，每一支的条件期望因子为 $b_e(k)/k_e$。这一步没有给出两份流各自的计数。

由 $|b_e|\le k_e$ 得
$$
      \partial_s D_{J,s}
         \le-\tfrac M2\sum_e J_e\partial_{J_e}D_{J,s}
                     + C V e^{-cM\log M}.
$$
确实统一有 $\mathbb E[k_e^2\mathbf1_{k_e>M}]\le C e^{-cM\log M}$。把该边强度乘 $t\ge1$ 读出其概率母函数；在卷积前的角积分上逐样本比较，配分比至多 $e^{2B(t-1)}$。取 $t$ 为 $M$ 的小固定倍数即可。沿 $r\mapsto(J\exp[-M(s-r)/2],r)$ 从零积到 $s$，用 (4) 便得 (2)。

## 选择正精度函数

以下为证 (1) 选择一个允许在时钟两端变小的函数。先验 $\rho_J$ 对 $0<u<1$ 有严格正的光滑密度 $p_J(u)$。$J\in[a,B]$ 时，在任何内紧区间，密度正下界和一阶导数上界可取一致常数。

给出所需正则性的证明。由[一维首次到达时间](../xy/clockpower.md#一维的首次到达时间)，从 $\log J$ 出发，在 $\log z$ 首达前取该文的扩散，$z>B$ 固定。时钟 $-2\log u$ 是首达时间 $T$ 加上一份独立的从 $\log z$ 出发的爆炸时间。设 $\nu=\sqrt{-2\mathrm i t}$，取非负实部，$|t|$ 充分大。写
$$
   H_\nu(y)=y^\nu\sum_{l\ge0}
            \frac{(y^2/4)^l}{l!\prod_{j=1}^l(\nu+j)} .
$$
相同的生成元公式给
$$
   \mathbb E e^{\mathrm i t T}
         =\frac{H_\nu(J)/I_0(J)}{H_\nu(z)/I_0(z)} .
$$
因为 $e^{\mathrm i t s}$ 模一，停时前所用解在 $0<y\le z$ 有界，可先在有限时间停住再取极限。级数除去 $y^\nu$ 后是一致的 $1+O_z(1/|\nu|)$，故特征函数的模至多 $C e^{-c\sqrt{|t|}}$。加独立时间不增其模，Fourier 反演给时间密度的各阶导数一致有界。另一方面，在 $T$ 落入任意固定正紧区间时，所引证明相对 Brownian 首达律的密度从下有一致正常数，因为停前 $e^{2X_s}\le z^2$。Brownian 首达密度在此区间也有一致正下界。独立的余下爆炸时间在任意 $(0,\epsilon)$ 有正概率，故卷积后的密度在正紧区间有一致正下界。换元至 $u$ 即得所述性质。

取一个光滑 $f>0$，使
$$
 \begin{aligned}
   &f(u)\le1,\qquad |f'(u)|\le (1-u)^2,\\
   &f(u)\sup_{\substack{a\le J\le B\\u/2\le v\le u}}
                      |(\log p_J)'(v)|\le1 .
 \end{aligned}                                                       \tag{6}
$$
确实用开区间内一列紧支撑非负光滑函数覆盖，每项乘足够小的正数使其对各上界的贡献至多 $2^{-j}$，取局部有限和即可。

## 改变先验后比较整张表

取 $v=v(u)=u e^{-\lambda f(u)/2}$。由 (6)，小 $\lambda$ 时这是 $(0,1)$ 上递增到自身的微分同胚，而且
$$
      \left|\log \frac{p_J(v)v'(u)}{p_J(u)}\right|\le C\lambda .
$$
在读 $Y$ 之前额外按 $u$ 逐键独立标记一批键 $T$，未标概率取
$$
          e^{-C_2\lambda}e^{C_3\lambda v}
                                 \frac{p_J(v)v'(u)}{p_J(u)} .
$$
先取下文所需的固定 $C_3$，再取 $C_2$ 足够大。未标概率介于 $1-C_4\lambda$ 和一之间，所以 $T$ 可耦合为独立密度 $C_4\lambda$ 删边集的子集。对已标边再读全部两向次数，只会增加后验均值的绝对矩。

固定 $T$ 和标记边的时钟。未标边的 $v$ 相对删图时钟律 $P_{J,-T}$，其密度比正比于
$$
                \exp(C_3\lambda\sum_{e\notin T}v_e)
                     \frac{Z_u(0)}{Z_{v,-T}(0)} .                   \tag{7}
$$
分子中标记边仍用已固定的原 $u$。这个比随各 $v_e$ 不减。事实上记 $\mu_e(u)$ 为相应无源整数高斯流的 $n_e^2$ 均值，则 $\mu_e(u)\ge\mu_e(v,-T)$。对 (7) 取关于 $v_e$ 的对数导数得
$$
        C_3\lambda+
        \frac{1}{v_e}
         \left[\frac{\mu_e(u)}{1-\lambda u_e f'(u_e)/2}
                                      -\mu_e(v,-T)\right]
                      \ge C_3\lambda-C\lambda .
$$
最后一步用 $u_e/v_e\le2$ 及
$$
      \mu_e(v,-T)\le\sum_{n\in\mathbb Z} n^2 v_e^{n^2}
                      \le C(1-v_e)^{-3/2}.
$$
首个不等式因为固定该边净数后，余图配分是删边真空配分乘一个模至多一的 Fourier 矩，而分母可只取零净数。由 $1-v_e\ge1-u_e$ 与 (6) 即得所需常数。取 $C_3$ 大于该常数。

所以由格条件，未标边的 $v$ 律随机支配 $P_{J,-T}$。对 (4) 的递减上界取 $m$ 次幂并用[时钟矩的温差比较 (5)](clockmark.md#相位比的时钟矩)，得
$$
      \mathbb E[D_{v,-T}^m\mid T]
          \le \mathbb E_{P_{J,-T}}D_{v,-T}^m
          \le D_{J-\lambda,-T}^m\qquad(1\le m\le1+c\lambda).
$$
最后按 $T$ 的独立上支配和[独立删图比较](../secondaxis/thinning.md#给定有向表)平均，将 $(J-\lambda)(1-C_4\lambda)^{C_m}$ 再放低到 $J-C\lambda$，得到 (1)。

所用精度只保证在每个内紧区间有正下界。统一精度在 (5) 之后按合计次数截断，仍未消去 $M$。两种界都未估计利用实际记录恢复宏观绕数的可能性超过所给上界时需要付出的其它代价。
