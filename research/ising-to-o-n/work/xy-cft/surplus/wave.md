# 整格窗中的位移标记

**研究推导，待复核。** 用[连续位置 (1)](position.md#三种读法)和[整格势的正式谱](../relative/variation.md#正式中心和局部标记的比较)。驻定势保持内部两色带符号置换及空间立方群，群积记为 $B$。取 $E_\lambda^B$ 中的标记，$0<\lambda\le3$。由[低层的初级性](../modulus/packet.md#低能读数在一步下封闭)，$\lambda>1$。令 $\beta=-\log_b\kappa>2$，$I=(-1/2,1/2)^3$。对含所有有限实矩的测试空间 $\mathcal X$，使用[单个位置的任意进位](digit.md)。

## 跨越通道的读取集

取 $0<\sigma\le1$ 使 $\sigma>\lambda-\beta$。在 $\overline I$ 上用 $\sigma$ 阶 Hölder 窗，$\sigma=1$ 指 Lipschitz。对每个 $f$ 有
$$
 \boxed{\quad
      \mathcal T_\lambda(f)
         =\lim_{t\to\infty} b^{-3t}
                   \sum_{z\in J_{b^t}} f(z/b^t)\, T_\lambda(z/b^t)
        \quad:E_\lambda^B\otimes\mathcal A\longrightarrow\mathcal X .
       \quad}                                                       \tag{1}
$$
极限在每个半范数中成立，误差至多 $C_u b^{-\epsilon t}\|f\|_{C^\sigma}$，可对全部半范数用同一 $\epsilon>0$。在各个整格胞分别取平移像，给出全空间的向量值分布。它有如下性质。

* 在[未读开集](position.md#三种读法)上是 $T_\lambda(x)$ 的通常积分。对任意窗，$\Gamma_0\mathcal T_\lambda(f)$ 是 $f(x)\Gamma_0 T_\lambda(x)$ 的通常积分。若 $\lambda<\beta$，不加 $\Gamma_0$ 也成立。
* 读数、量级及整格平均满足
$$
  \begin{aligned}
    \mathscr J_{\le A}\mathcal T_\lambda(f)u
                   &=\int_I f(x)\exp(x\cdot P)u\,dx \quad(A\ge\lambda),\\
    \mathscr P\mathcal T_\lambda(1)&= b^{3-\lambda}\mathcal T_\lambda(1)U_\lambda,
             \qquad \mathscr P=\sum_{e\in J_b}\mathscr L\tau_e .
  \end{aligned}                                                      \tag{2}
$$
  第一行在截止 $A$ 内计算。特别 $\mathcal T_3(1)$ 是[正式中心上 $\mathscr J_3$ 的逆](../relative/variation.md#记号与结论)。这里总平均的归一由真实位移给定，没有额外对数因子。
* 定义 $H_\lambda(k)=\mathcal T_\lambda(e^{ik\cdot x})$。它在 $k\in\mathbb C^3$ 上整，任一输出半范数下至多为 $C(1+|k|)^\sigma e^{|\operatorname{Im} k|_1/2}$。精确的频率关系为
$$
   \boxed{\quad
        \left(\sum_{e\in J_b}e^{ik\cdot e}\mathscr L\tau_e\right)
                H_\lambda(k)=b^{3-\lambda}H_\lambda(bk)U_\lambda .
      \quad}                                                        \tag{3}
$$
  这是整格势在非零频率的作用。$H_\lambda(k)$ 不必是 $B$ 不变向量，故左侧不依赖任一非零频率处的谱假设。

### 常数窗余项

对 $E_\lambda^B$ 取
$$
             Z=b^{-3}\mathscr P\mathscr j_\lambda L_\lambda^{-1}
                                                   -\mathscr j_\lambda .
$$
全体 $\mathscr J_{\le3}Z$ 为零。由[平移商 (1)](../weakform/digit.md#平移在低能量商上的作用)，零次平移项恰好抵消，一次项按 $e,-e$ 求和消失，二次以上能量大于三。输入、输出保持 $B$ 不变，因而存在固定 $\eta>0$，
$$
       |\mathscr P^n Z|_u\le C_u b^{-\eta n},\qquad
       \mathscr P^n Z\in\mathcal X_{\ge3+\eta}.                     \tag{4}
$$
此处对有限维输入取算子半范数。第二式由平移和倍率的上三角性及三以上的能级隙得到。第一式可以直接用[整格势的实矩谱尾](../relative/variation.md#整格势在所有有限矩的谱尾)。具体地，低读数共同核是 $1-Q$ 的像，$Q$ 是到三为止的**单点**谱投影之和，它与 $B$ 交换。用 $Q Q_0+(1-Q)(1-Q_0)$ 共轭至实部共同核，实段有统一指数尾，至多 $m$ 次正阶插入只多付多项式，略降 $\eta$ 即可。相同论证给任意 $B$ 不变的该核输入，右边再乘较强的输入半范数。

### 从低位平均再放开高位

记 $M_t(f)$ 为 (1) 的第 $t$ 项，选 $\gamma<\beta$ 且 $\gamma+\sigma>\lambda$。把 $J_{b^{t+1}}$ 中的位写成 $bz+e$。用
$f(z/b^t)$ 代替 $f((bz+e)/b^{t+1})$ 后，
$$
    M_{t+1}(f)-M_t(f)
      =b^{-3t}\sum_{z\in J_{b^t}} f(z/b^t)
                   B(z,t) Z L_\lambda^{-t} +\mathcal E_t .          \tag{5}
$$
若 $\lambda\ge\beta$，由[任意进位 (1)](digit.md#不读被碰到的一个字母)在 $d=\gamma$ 的全读估计，误差的每个半范数至多
$C_u(1+t)^{2m} b^{-(\gamma+\sigma-\lambda)t}\|f\|_{C^\sigma}$。若 $\lambda<\beta$，取 $\gamma=\lambda$ 即可。统一可取 $\gamma\le\lambda$。

将 $f(z/b^t)$ 分解为 $f(0)$ 加上逐次保留最高 $1,\ldots,t$ 位时的增量。第 $k$ 档增量只依赖高 $k$ 位 $w\in J_{b^k}$，模至多 $C b^{-\sigma k}\|f\|_{C^\sigma}$，其中 $k=0$ 包括常数。低 $t-k$ 位全部求和，(5) 中该档为
$$
       b^{-3k}\sum_{w\in J_{b^k}} \Delta_k f(w)\,
           B(w,k)\big(b^{-3(t-k)}\mathscr P^{t-k}Z\big)
                                               L_\lambda^{-t}.
$$
先对括号内用 (4)，再对 $B(w,k)$ 用 $d=\gamma$ 的全读上界，故代价至多
$$
       C_u(1+t)^{2m}\|f\|_{C^\sigma}
        b^{-(\gamma+\sigma-\lambda)k}
        b^{-(3+\eta-\lambda)(t-k)} .
$$
两段都有严格正隙，逐档及逐 $t$ 求和得 (1)。这里若丢掉低位平均的抵消，只以各个位置的上界计费，就不能处理能量三。

相同推导还允许把 (1) 中 $\mathscr j_\lambda$ 换成任意一份 $B$ 等变提升 $V_\lambda$，条件是
$\mathscr J_{\le3}(V_\lambda-\mathscr j_\lambda)=0$。对两列之差直接把 $V_\lambda-\mathscr j_\lambda$ 代入 (4) 和高低位分解即可。特别在 $\lambda=3$，可一开始就用正式整格中心代表。这时 (5) 的 $Z$ 恰为零。

### 读数与更新

(1) 在开孔和加 $\Gamma_0$ 后由[位置延拓](position.md#位置一致的余项)直接成为通常积分。第一条 (2) 由该文的 (2) 逐点求和得到。用 $z'=b^t e+z$ 的唯一表示和该文的 (3)，有
$$
    \mathscr L\tau_e \mathcal T_\lambda(f)
      =b^{3-\lambda}\mathcal T_\lambda
        \big(\mathbf1_{(e+I)/b}(x) f(bx-e)\big)U_\lambda.          \tag{6}
$$
右侧先按 (1) 对这个子格胞单独求极限，其存在由左侧保证。子格胞边界与读取集有正距，此处也可直接沿边界做光滑切分，按常规积分取极限。对 $f=1$ 求和得 (2) 第二行。$\mathcal T_\lambda(1)$ 的 $\lambda$ 读数为恒等，因此在 $\lambda=3$ 时由已知中心同构得所述识别。对 $f=e^{ik\cdot x}$ 乘 $e^{ik\cdot e}$ 再相加得 (3)。复频窗在 $C^\sigma$ 上是整函数，半范数上界由一致范数和一阶导数界插值得到。

更一般地，任一 $b$ 进子格胞 $J=(z+I)/b^t$ 的整窗有精确值
$$
     \mathcal T_\lambda(\mathbf1_J)
       = b^{-3t}B(z,t)\,\mathcal T_\lambda(1)L_\lambda^{-t}.
                                                                    \tag{7}
$$
这是 (6) 的迭代，含有通道读取集时亦成立。若 $\lambda=3$，$U_3u=u$，(7) 在 $u$ 上正是一个整格中心插入沿任意位置反向传播后的结果。此时积分的定义来自 (1)，并未把读取集上的全标记假设为逐点可积函数。
