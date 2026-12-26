# 单点能量场的创建算子由窄横向波包读出

**研究推导，待复核。** 取[单点高斯场](../modular/weyl.md)及[光向能带上的创建算子](../modular/quantumline.md)的设定。记 $p=P_v$，$F_E=\mathbf1_{[0,E]}(p)$，$\mathcal M=M(W)$，$W=\{u>0,v<0\}$，$\Pi$ 表 $p>0$ 且外楔交半径为零的投影。在 $\mathcal K=\Pi\mathcal H$ 中取标签。内积第二槽线性。

## 高频创建

写 $a_L^*,a_R^*$ 为两侧创建算子。对任一固定 $\delta>0$，取标签 $h_j$，每枚支于 $p$ 的某个有界谱段 $[\delta,D_j]$，上端允许增长。假设 $h_j$ 在 $\mathcal K$ 弱趋零。则
$$
 \boxed{\quad
 \begin{aligned}
        a_L^*(h_j)A'\Omega-A'h_j&\longrightarrow0
                              &&(A'\in\mathcal M'),\\
        a_R^*(h_j)A\Omega-Ah_j&\longrightarrow0
                              &&(A\in\mathcal M).
 \end{aligned}
 \quad}                                                             \tag{1}
$$
这里作如下限制。$A'\Omega,A\Omega$ 属于 $\operatorname{Dom}p$。标签的弱收敛还要求经相应实空间分解后保持，或可由这样的标签一致逼近。精确定义是，左式用 $E_*=\Pi E(W)$，右式用 $J_W E_*$。对每个 $\epsilon>0$ 有两列相应实空间中的弱零向量 $b_j,c_j$，使
$$
                    \limsup_j\|h_j-b_j-i c_j\|\le\epsilon.
$$
$b_j,c_j$ 不要求谱段有界。这一条件在下节的全部缩放波包上都满足。

### 同侧的一次交换

取左侧为例。先由[数目界 (4)](../modular/quantumline.md#同侧交换子和数目界)得
$$
       a_L(h_j)\psi\to0,\qquad
       \|a_L^*(h_j)\psi\|^2-\|h_j\|^2\|\psi\|^2\to0
                      \quad(\psi\in\operatorname{Dom}p).
$$
在 $F_E$ 上，(4) 对所有上端有共同界，故湮灭映射从整个 $p\ge\delta$ 的标签空间到向量空间为反线性 Hilbert–Schmidt 映射。提升到 $\operatorname{Dom}p$ 时用能量二进带的绝对和。两类算子从该图域到原空间的范数均至多 $C_\delta\|h_j\|$。创建式再用同侧正则交换关系即可。

对 $b\in E_*$ 记 $\Phi(b)=\Phi_L(b)$。对任意 $\psi\in\operatorname{Dom}p\cap\operatorname{Dom}\Phi(b)$ 和任意固定有界正频段标签 $h$ 有
$$
 \langle a_L^*(h)\psi,\Phi(b)\psi\rangle
      =\langle h,b\rangle\|\psi\|^2
                       +\langle\Phi(b)\psi,a_L(h)\psi\rangle .       \tag{2}
$$
可先对 $\widehat g(p)\eta$ 型标签用[创建算子的有界差商](../modular/quantumline.md#用真空以外的向量求导)。在 $W_L(tb)$ 与差商伴随的交换子中，逐时刻用 Weyl 关系。令差商步长趋零，标量差商由 $2|t|\|\eta\|\|b\|$ 控制，乘以可积的时间核。两外槽只用差商在 $\psi$ 上收敛，故得到
$$
  \langle a_L^*(h)\psi,W_L(tb)\psi\rangle
       -\langle W_L(-tb)\psi,a_L(h)\psi\rangle
               =it\langle h,b\rangle\langle\psi,W_L(tb)\psi\rangle.
$$
有界频段内的标签用稠密性延拓，对 $t$ 在零点求导即得 (2)，不需要 $W_L(tb)$ 保持能量图域。

令 $\psi=A'\Omega$，则 $\Phi(b)\psi=A'b$。对弱零列 $b_j\in E_*$，有
$$
         \|A'b_j\|^2-\|b_j\|^2\|\psi\|^2\to0.
$$
事实上 $\Phi(b_j)^2\Omega-\|b_j\|^2\Omega$ 弱趋零。由[高斯有序矩 (3)](../modular/weyl.md#有次序的真空矩)，这批向量的内积是相应标签内积平方的两倍，用它们所在闭线性包的固定生成向量测试即可。现在把 $A'^*A'$ 移到该平方向量的左侧即得。对 $b_j+i c_j$ 亦然，展开后用 $\Phi(b_j)\Phi(c_j)\Omega-\langle b_j,c_j\rangle\Omega$ 的相同弱收敛，理由为两项交叉配对。这里不要求高斯子空间在整个磁空间稠密。

以 (2) 分别配 $b_j,c_j$，用湮灭强零控制误差。由两份平方范数公式得
$$
 \limsup_j\|a_L^*(h_j)A'\Omega-A'(b_j+i c_j)\|^2
             \le \epsilon^2\|\psi\|^2 .
$$
再用 $\|A'\|$ 乘标签逼近误差，令 $\epsilon\downarrow0$。这证明 (1) 左式，右式对调两边即得。

## 两种横向缩放

使用[重数坐标](radial.md#去掉横向坐标)及横向 Fourier 变换，
$$
       \mathcal K=L^2(dp/p\,dy;\mathcal V),\qquad Y=y .
$$
$\mathcal V$ 为重数空间中 $\widehat R=0$ 的部分，不要求它约化质量。采用 $k=P_y$ 以及 Fourier 核 $e^{-iky}$。任给 $y_0\in\mathbb R$，$n\to\infty$，$\rho_n=1$ 或 $\rho_n=n$，定义等距酉
$$
          D_n h(p,y)=\sqrt n\,h(p/\rho_n,n(y-y_0)).                  \tag{3}
$$
若 $h$ 支于某固定正紧频段，则 $h_j=D_j h$ 满足 (1)。确实 $D_n$ 在横向把任一固定向量集中到 $y_0$，故弱趋零。实空间 $E_*,J_W E_*$ 均由 $D_n$ 保持。模推进只伸缩 $p$，模共轭在 $p,y$ 上复共轭并在重数上取一个固定实结构，由其对 $p,Y$ 及横移、推进的作用即得。故实空间复张成稠密给出 (1) 的逼近条件。第二种缩放的正频率下端还可随 $n$ 同步增长。

## 读出混合项

令 $C(h,k)=[a_L(h),a_R^*(k)]$ 为[混合交换子 (7)](../modular/quantumline.md#混合交换子)。在 $\operatorname{Dom}p$ 向量对上可按两项内积之差解释。对 $A',A$ 如 (1)，$h,k$ 各支在正紧频段，有
$$
 \boxed{\quad
   \langle D_n h,A'^* A D_n k\rangle
             -\langle A'\Omega,C(D_n h,D_n k) A\Omega\rangle
                              \longrightarrow0 .
       \quad}                                                       \tag{4}
$$
只要把 (1) 用于第一项，再用两侧湮灭强零即可。特别当 $A'=1$ 时，右侧读数是 $\langle h,k\rangle\omega(A)$，可用 $a_L^*(D_n h)\Omega=D_n h=a_R^*(D_n h)\Omega$，全部改为右侧的创建与湮灭。由 (7) 的一致范数上界及 $D_n$ 的等距性，(4) 本身延至任意 $h,k\in\mathcal K$。

若在任意非空小双锥内取局部有界算子按小支撑的光滑时空平移核平均，真空向量在 $\operatorname{Dom}p$ 图范数下稠密。先取更小双锥的真空稠密性，再施一份固定小支撑的 $v$ 平移卷积。该卷积在真空上从 Hilbert 空间有界至图域，最后让核趋于单位脉冲即可。
