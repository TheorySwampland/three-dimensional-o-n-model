# 整格插入在一枚标记附近的两尺度估计

**研究推导待复核。** 沿用[短簇公式](cluster.md)、[驻定势变分 (1)–(2)](../relative/variation.md#记号与结论)。取一枚正式测试 $R$，假设
$$
      R\in\mathcal X_{\ge3},\qquad
      V=\mathscr J_3 R,\qquad U_3 V=V .                              \tag{1}
$$
这里 $\mathcal X=\mathcal S_\infty\otimes\mathcal A$，低能量坐标及下界见[平移商](digit.md#平移在低能量商上的作用)。全立方及内部带符号置换的不变性留到[取接触项](reciprocity.md)再用。只在 $\mathcal A$ 的核上计算。本页不对形式参数微分。

取固定分离配置 $X=(x_i)$，$b^k x_i$ 均为整数，标签 $u_i$ 的能量是 $\delta_i$。写 $N=b^k$，$F_k(X;u)$ 为[归一乘积 (1)](smooth.md#归一读数)。以下在固定分离紧集及有界标签上一致。令
$$
                    D_k(z)=\nu(F_k(X;u)\,\tau_z R).
$$

## 近处保留精确局部投影

固定一个槽 $i$，写 $\delta=\delta_i$，$z=N x_i+y$，$y\in\mathbb Z^3$。定义局部矩阵
$$
             Q_{\mu,\delta}(y)a=
                  \mathscr J_\mu\big((\mathscr j_\delta a)\,\tau_y R\big).
                                                                    \tag{2}
$$
取整数 $0\le j\le k$，$b^j\le |y|\le b^{j+1}$，$y=0$ 时取 $j=0$。也允许固定倍数的环。设 $k-j$ 充分大，使这枚插入与其它各槽保持宏观距离。则对任意 $A>0$，可取一有限截止 $T$ 使
$$
 \boxed{\quad
 D_k(N x_i+y)
   =\sum_{\mu\le T}K\big(X;u[i\gets
              L_\mu^k Q_{\mu,\delta}(y)L_\delta^{-k}u_i]\big)
                 +O_A\big(b^{-3j} b^{-A(k-j)}\big).
       \quad}                                                       \tag{3}
$$
右端 $K$ 是连续极限核。$\mu$ 槽使用整个实际能层。$b^{-3j}$ 使这一式能先在所有格点上求和。特别 $|y|\le C b^{k-s}$、$s$ 足够大时，总误差至多 $C_A b^{-As}$，与 $k$ 无关。

### 对一份插入的传播

写 $R=\mathscr j_3 V+R_>$，后者能量下界至少 $3+\epsilon$，某个 $\epsilon>0$，由零阶有界能带有限维。考虑[轮流置零](digit.md#任意有限点的同一次移动)的一条 $j$ 位路径，以及提升 $b^{3j}R$。到第 $l\le j$ 步时，按自己的当前格心读取，所得在任一固定输出范数中均为 $O(b^{3(j-l)})$。对第一项这是[单点归一上盖的证明](smooth.md#归一读数的整份局部上盖)，用到 $L_3^{-j}V=b^{3j}V$。第二项由[任意实段与形式分段 (3)](digit.md#任意有限点的同一次移动)给
$$
                 C(1+l)^m b^{3(j-l)-\epsilon l}.
$$
因此对前 $j$ 步，$b^{3j}R$ 可以代替一枚能量三的归一单点，保持[完整簇上盖 (7)](smooth.md#归一读数的整份局部上盖)及其中第 $l$ 步的乘积余项。这里只说上盖，不将整枚测试的低层坐标换成单点。

### 保留簇中心的所有层

将 $x_i$ 移至零，$x_l$ 同时改为 $x_l-x_i$。取内簇
$$
             B=b^{3j}(\mathscr j_\delta L_\delta^{-k}u_i)\tau_y R ,
$$
外部标签保持原样。先粗化 $j$ 步，在各自的前 $j$ 步把原有标签读成
$L_{\delta_l}^{-(k-j)}u_l$
再按 $j$ 步归一。将 $R$ 当上一段的归一测试。单点间距在 $j$ 步单位中有固定下界，$y=0,j=0$ 则内簇就是一枚固定测试。外部尺度为 $b^{k-j}$。

于是[分组估计 (3)](cluster.md#得到整数格的局部组)适用，任意指定幂的误差按 $b^{-(k-j)}$ 计。其证明逐步只用上述局部上盖，标签余下的 $O((1+k-j)^C b^{(k-j)\sum_l\delta_l})$ 可提高精度吸收。特别，对所有点共同移动 $a_j$ 后，到第 $j$ 层时内簇在截止内的投影为
$$
                 \mathcal T(a_j/b^j)L^j\mathscr J_{\le T} B .
$$
这里 $L$ 为分层直和，$a_j$ 是[错开空格的平移](digit.md#任意有限点的同一次移动)。按[补回位置](cluster.md#精确补回位置)再到尺度 $b^{k-j}$，外端全还原，内簇留下 $L^k\mathscr J_{\le T} B$，误差仍可取任意幂。除回 $b^{3j}$ 即为 (3)。该证明对 $j=0$ 直接使用[任意格位的局部测试 (6)](smooth.md#对任意分离格位的局部测试)即可，包含 $y=0$ 的重合项。

## 近处投影的一次壳增量

取光滑径向 $\zeta$，单位球为一，半径二以外为零。置
$$
  B_{\mu,\delta}(n)=\sum_{y\in\mathbb Z^3}\zeta(y/b^n)\,Q_{\mu,\delta}(y),
        \qquad \mathcal M(T)=L_\mu^{-1}T L_\delta .
$$
$\mathcal M$ 在该矩阵空间上的实部为 $b^{\mu-\delta}$ 倍恒等。对任意固定 $\mu,\delta$，
$$
 \begin{aligned}
      B_{\mu,\delta}(n+1)-B_{\mu,\delta}(n)
           &=\mathcal M^n A_{\mu,\delta}+E_{\mu,\delta}(n),\\
      A_{\mu,\delta}a
           &=\int_{\mathbb R^3}(\zeta(v/b)-\zeta(v))\,
                                       C_\mu(0,v;a,V)\,dv,\\
      \|E_{\mu,\delta}(n)\|
           &\le C b^{(\mu-\delta-\epsilon')n}
 \end{aligned}                                                       \tag{4}
$$
对某个 $\epsilon'>0$。特别去掉共轭幂后，剩余项指数可和。

证明时取 $y=b^n v$ 落在增量的固定环内。在 (2) 中将 $R$ 换成 $\mathscr j_3 V$ 的部分为
$$
               b^{-3n}L_\mu^{-n}
                            C_\mu^n(0,v;L_\delta^n a,V),
$$
由[能量坐标 (1)](smooth.md#归一读数)及 (1) 得到。另一部分是 $O((1+n)^C b^{(\mu-\delta-3-\epsilon)n})$。确实以共同平移将两点的形式下界 $\delta,3+\epsilon$ 送入[乘积上盖 (5)](digit.md#任意整数位置的乘积和差分)的 $\mathscr L^n$ 版本，再用[移回有限能量 (5)](smooth.md#先作任意阶格差)和 $L_\mu^{-n}$。在环上求和时，第一部分以任意阶逼近换成 $C_\mu$，由光滑性，网格求积误差至少有 $O(b^{-n})$ 的相对幂次上盖。第二部分直接求和并稍减 $\epsilon$。这就得到 (4)。

## 远处可直接取极限

取 $f$ 为光滑有界函数，在各个 $x_i$ 的一个邻域恒为零。则
$$
       \lim_{k\to\infty}\sum_{z\in\mathbb Z^3} f(z/N)D_k(z)
             =\int_{\mathbb R^3} f(w)K(X,w;u,V)\,dw .              \tag{5}
$$
在此先固定 $X$ 为 $b$ 进有理点。对紧支 $f$，把 $R$ 的首层换成 $N^{-3}\mathscr j_3 L_3^{-k}V$，其余由[格位乘积 (5)](digit.md#任意整数位置的乘积和差分)至多 $C(1+k)^C N^{-3-\epsilon}$。故由[同格逼近 (2)](smooth.md#归一读数)和普通 Riemann 和得到。

说明远尾。若 $D=|z|/N$ 足够大，则有
$$
                     |D_k(z)|\le C N^{-3} D^{-3-\epsilon_1}
                                                                    \tag{6}
$$
其中 $0<\epsilon_1<\Delta$ 可任取。对原有诸标记作为一簇，远处 $N^3\tau_z R$ 为另一簇，先作 $k$ 次粗化。第一簇的归一输出在所有固定范数一致有界，另一簇同样，且在自己的中心作局部测试时仍有能量下界三。后一条由[各个位保持下界](digit.md#平移在低能量商上的作用)及上文的一份插入传播。分组误差为任意 $O_A(D^{-A})$，由[分组估计 (3)](cluster.md#得到整数格的局部组)的逐层证明，沿共同移动后的两条位置集合，间距至少 $c D b^{k-l}$。两簇最后的距离与 $D$ 同阶。第二簇在 $\nu$ 下均值为零，第一簇可减均值，剩余能量至少是 $\Delta$。对两位置作[格位乘积估计](digit.md#任意整数位置的乘积和差分)，吸收对数幂并除回 $N^3$，即 (6)。同样估计对 $R=\mathscr j_3 V$ 单独成立，取极限得连续核的可积尾。故 (5) 对所列 $f$ 均成立，无需另在无穷远施加变分条件。
