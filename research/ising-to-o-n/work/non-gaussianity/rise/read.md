# 四分量在共同纪录上的有序弱桥，无须二荷比正底

**研究推导，待复核。** 在三维最近邻、零外场、单位球面、$N=4$ 的[偶周期磁化率端点](../../continuity/endpoint.md)，先在该温度取周期热力学极限 $\pi$。设 W，即磁窗按自身方差归一的所有极限均满足四点 Wick 式。取以下尺度 $s$：

* [共同纪录](transit.md#把二荷比也计入纪录)的内档条件 (2)，$K_i\lesssim k_s$，$9/2<\sigma<6$，$\nu>6$，且 $s$ 是指数 $3/2<\rho<2$ 的二荷纪录。
* 取[原图真三荷分离公式 (1)](../axispair/fullword.md#结论)适用的保留列，另要求[严格向外幂](range.md#向外幂)。
* 用[同一次读取的有效图](short.md#读路后的分离点)及[有效尺度极限](../frame/baseline.md#如何取有效尺度极限)，$q$ 是已经扣去旧桥前缀时间的实际半径平方表，在测量盒前方的整侧未动。以下各项有限参数检验一并加入。

所用 $g_s,b_s,k_s$ 由 $\pi$ 定义。$d_s=b_s/g_s$ 可以趋零。没有把 $k_s$ 换成 $b_s^4/g_s$。

## 响应的同高质量

采用[实际系数的抵消](../harmonic/nativeclock.md#所用的矩及结论)的普通桥 $\mu=\mu^q_{W,f}$，非负终窗 $f$ 与紧盒 $K_0$ 第一坐标留正间隙，任意非负弱端 $W$ 取 $V_q(W,f)=1$。令 $T_i$ 是格点原始时间，$p$ 是整条桥的末图，置
$$
    m=s^3 b_s,\qquad
         \gamma=\sqrt{k_s}/(\sqrt3 b_s),\qquad
         \mathcal R(U)=\frac1{m\gamma}
              \sum_{i/s\in U}\chi_i T_i V_p(i,f) .
$$
$\chi_i$ 为[三根行折扣](locus.md#位置和单位)。则
$$
  \boxed{\begin{aligned}
     &\limsup_s\mathbb E_\mu\mathcal R(K_0)^l<\infty
                                         &&(1\le l<\infty),\\
     &\lim_{\epsilon\downarrow0}\limsup_s\mathbb E_\mu
        \iint_{\substack{x,y\in K_0\\ |x_1-y_1|<\epsilon}}
                     \mathcal R(dx)\mathcal R(dy)=0 .
      \end{aligned}}                                                \tag{1}
$$
特别得到该处假设 M。

### 一胞的分离项

在边长 $d$ 的格胞中先只加 $n$ 个互距至少 $d/J$ 的位置，$n$ 固定充分大，$J$ 固定二次幂。还可以要求所有位置落在宽 $\epsilon s$ 的指定第一坐标层内。把 $\mathcal R^n$ 的这份未取期望的和记为 $Z$。写 $\alpha=3-\sigma/2>0$。有
$$
           \mathbb E_\mu Z
              \lesssim (d/s)^{\alpha n-C_0-C_n\eta}
                 \min\{1,(\epsilon s+1)/d\}^{n-1-\lceil3n/4\rceil}.
                                                                    \tag{2}
$$
无层限制时去掉最后因子。$C_0$ 由增长常数决定，$C_n$ 可读 $n$，$\eta$ 可在选定这些参数以后任取小正数。

固定桥后，末图的 $n$ 份二点之积由同一实轴的 $2n$ 腿矩上控。具体将 $X=\sqrt2\,s^1$ 作实际实轴，在平面振幅上用格条件，再在平面内给出实轴绝对值，用符号 Ising 的第二 Griffiths，见[响应的各阶总和](../fock/shroud.md#响应的各阶时间总和)。故
$$
              \prod_i V_p(i,f)
                     \le\left\langle X_f^n\prod_i X_i\right\rangle_p .
$$
在真桥按时间先后切开 $n$ 处，保留各自实际配对。初始图 $q$ 上每个位置有主桥的两枚腿和末图的一枚腿，无同中心自配。两个位置之间至多有一条主桥相邻段和一条新增配对，所以[任意奇圈 (1)](knot.md#指定配对)适用。外端仅有一枚 $W$ 和 $n+1$ 枚 $f$。切口次序和真实配法数都只读 $n$。

按 $d^{-3}$ 计数逐叶求和，每条保留树边的平方由[位移行和 (3)](locus.md#位置和单位)付 $C L^{2\eta}$，合入 $L^{C_n\eta}$，其中 $L=s/d$。每个未保留边的叶点至少还能付层内体积比例，或删边后各连通分支的根点各付一次。最后由
$$
          u_3=\sqrt{k_s}(s/r)^{\sigma/2}\tau^{3\lambda'/2}
                        \lesssim_\kappa\sqrt{k_s} L^{\sigma/2},
                \qquad m\gamma=s^3\sqrt{k_s/3},
$$
因 $3\lambda'>\sigma$，故 $d^3u_3/(m\gamma)\lesssim L^{-\alpha}$，得 (2)。若 $d$ 在固定底档，不要求任何分离，直接用[底档界](locus.md#固定底档)和 $k_s\gtrsim s^{-\sigma}$，仍有 (2)。

### 从小胞加回全盒

取 $n\ge l$ 使 $\alpha n>C_0+10$，且 (2) 的层幂至少二。取 $\eta$ 足够小使 $\alpha n-C_0-C_n\eta>9$。在每个胞内以 $\mathcal R$ 限制所得非负权独立抽 $n$ 次。分离概率过半时付两倍分离项，否则某座 $J$ 进子胞承载至少 $c_n>0$ 的原权，因两点邻近须在相邻子胞且只有固定多个点对。后一情形用 $c_n^{-n}$ 乘子胞的 $n$ 次幂和。$J$ 在 $n$ 后取，使递推至 $d$ 处的费用至多 $C(s/d)$，每档胞数至多 $C(s/d)^3$。格盒可先用固定座二进胞覆盖，最上层边长与 $s$ 可比且不超过 $s$。故 (2) 对整盒及指定窄层分别给
$$
         \mathbb E_\mu\mathcal R(K_0)^n\lesssim1,\qquad
         \mathbb E_\mu\mathcal R(K_0\cap\text{窄层})^n
                         \lesssim(\epsilon+s^{-1})^2 .
$$
取 $O(1/\epsilon)$ 个相邻窄层最大值，再按 Hölder 把总量的一份还原，得到 (1)。整个论证只需本次固定的 $n,J$ 及有限种算子模板族；不同 $l$ 可在有效性条件上逐次取对角线。

## 最后一枚时间和终点

[余图分离点 (3)](short.md#读路后的分离点)给[平面输入 H](../harmonic/nativeseed.md#所需的平面输入)。(1) 给 M，故[弱端改价抵消](../harmonic/nativeclock.md#所用的矩及结论)与[带权时间恢复](../harmonic/nativestop.md#空间等式确定带权时间的位置)已可接通。取[两个终窗交换 (1)–(2)](../axispair/terminal.md#结论)，在任一实际停法后可对固定连续空间测试换终窗。特别对一般覆盖窗 $f$（无需和内区有高度间隔）及弱行极限 $h$，$B$ 为定标真实终点，$X_t$ 为定标位置，时间已除以 $m$，有
$$
 \boxed{\quad
   \int\delta_B(dz)\int_{t_1<\cdots<t_n}
          \prod_{j=1}^n [\delta_{X_{t_j}}(dx_j)\,dt_j]\,d\mu
         \ \longrightarrow\
         2^{-n/2} h(x_1)
             \prod_{j<n}G(x_j-x_{j+1})
                 G(x_n-z)f(z)\,d\mathbf x\,dz .
     \quad}                                                        \tag{3}
$$
$G$ 为共同分离列的磁核极限。上述应用不需要先对报告选择的任意格点集证明一访绝对连续性。

因而[避锥费用 (1)](horn.md#单臂结论)在本页的四分量共同纪录上仍成立。其证明从 (3) 及普通占时高矩开始，先传有界势的 Laplace 读数再取方向网，余下不使用 $d_s$ 正底。此处仍是固定一段的第一臂。把这份节省在同一张真实桥上逐段相乘，仍需足够多的可用纪录和可留出的空带，尚不能由 (3) 单独推出磁四点严格亏损。
