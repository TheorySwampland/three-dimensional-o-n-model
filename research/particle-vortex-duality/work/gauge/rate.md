# 响应阈值首阶余项的一个幂界

**研究推导，待复核。** 沿用[定向符号链](chain.md)的全部记号。将该页任意固定的首阶余量换成
$\eta=g^{1/120}$。以下指数只为留出足够余地。常数均允许依赖固定的 $\kappa>0$。

## 结论

当 $g>0$ 充分小时，
$$
   m_{\rm b}^2\ge -2a_*g^2+2g^{2+1/120}
    \quad\Longrightarrow\quad
    \mathbb E(\mathfrak f,h)^2\ \ge\
       (1-Cg^{11/24})\|P_{\rm ex}h\|_2^2                           \tag{1}
$$
对所有热力学聚点成立。因此对固定 GG 参数，$N$ 充分大时，
$$
 \boxed{\quad
    4\kappa(1-\lambda_K^2)+\Delta_{N,K}
         \le t_{{\rm C},N}
         \le 4\kappa+C_{\kappa,d,e}\frac{e^2}{\epsilon}
                                        (e\sqrt\epsilon)^{1/120}.
 \quad}                                                            \tag{2}
$$
式 (2) 的上界仍随去格距发散。这里逐项给出[回路占时](occupation.md)和[符号链求和](chain.md#链的求和)所需的统一参数估计。为避免把小误差误用于大步数，所有 $g$ 均取 $0<g\le\eta^{120}$，最后代入等号。

## 终点条件的代价

先把[桥段平均 (5)](bridge.md#一段随机游走的条件方差)定量化。对 $R,D\ge1$，
$$
 \begin{aligned}
     0\le G_*-c_R&\le C R^{-1/2},\\
     D^{-1}\mathbb E{\cal J}_D(S_D)&\ge\tfrac23 c_R-C R/\sqrt D,\\
     D^{-1}\mathbb E{\cal U}_D(S_D)&\ge\tfrac43G_*-C/\sqrt D .
 \end{aligned}                                                     \tag{3}
$$
第一式积分 $(1-\Lambda/12)^R/\Lambda$。第三式中未扣均值的误差由 $p_k(0)\le C(1+k)^{-3/2}$ 求和。第二式中未扣均值的纵向项非负。故只需把扣除的条件均值平方界到 $O(\sqrt D)$，$j$ 另乘 $\|C_R\|\le R/12$。

对所有可达的 $|z|\le cD$，换一份独立同分布步长律
$$
        p^\theta(\xi)=\frac{e^{\theta\cdot\xi}}
                               {\sum_{|\xi'|=1}e^{\theta\cdot\xi'}},
          \qquad \mathbb E^\theta\xi=z/D .
$$
$c$ 充分小时，均值映射在零点的一阶矩阵为 $I/3$，故 $\theta$ 可取在固定小紧集。条件在 $S_D=z$ 后桥律不变。由[同一 Fourier 反演](bridge.md#一段随机游走的条件方差)，
$p_D^\theta(z)\ge c'D^{-3/2}$ 且 $\sup_x p_k^\theta(x)\le C(1+k)^{-3/2}$，常数对 $\theta$ 一致。具体地零点附近除去均值相位后其二次型为步长协方差，特征值有统一正下界，三阶余项有共同界。在全 $\pi$ 点符号照旧，外部绝对值与一有正距离。小步数直接用六个正概率的下界。

所以桥前半的期望访问表由 $C\sum_{k\le D}p_k^\theta(x)$ 控制，后半用反向偏移 $-\theta$ 与终点平移。其平方和是 $O(\sqrt D)$，因为两步数 $j,k$ 的交叠和至多
$C(1+\max(j,k))^{-3/2}$。其余 $|z|>cD$ 的总概率指数小，条件均值平方可用 $O(D^2)$。得 (3)。

依次取 $R\asymp\eta^{-2}$、奇数 $D\asymp\eta^{-6}$，两个倍数均可足够大，使 $a=a_*-\eta$ 时
$$
         \mathbb E F_D(S_D)\ge (a+\eta/2)D/3,\qquad
         0\le F_D(z)\le C R D^2\le C\eta^{-14}.                    \tag{4}
$$
后式用总步数及总占时二阶矩。

## 截断与真实背景的统一性

在[回路占时证明](occupation.md#过密的起点)中，$\theta,\delta$ 都取充分小的常数乘 $\eta$，$K$ 取充分大的常数乘 $\eta^{-15}$ 再向上取整。由 (4)，$\theta c_\kappa K$ 足以吸收遗漏的满段代价。令
$$
                   T_0=D,\qquad H_0=\eta^{-40}.
$$
$\mathcal B$ 外的任意所需一二阶时间矩至多 $C D^C e^{-cD}$。在 $\mathcal B$ 内，
$$
 U_0+h_g(\Delta)^2\le C D^2 H_0^2\le C\eta^{-92},\qquad
 \|\nabla\Delta\|_1\le C D^2 .
$$
所以[模长上界 (3)](occupation.md#两个独立副本的相位差)所用 $g^2$ 乘截断上界为 $o(\eta)$，而 $m_b=1+O(g^2 D)$。光滑截断按 $\chi_{H_0}(x)=H_0\chi_1(x/H_0)$，$h_g''$ 的模至多 $C(H_0^{-1}+g)$。每个 $V_b$ 的梯度分量至多 $C H_0D^2$，Hessian 绝对行和至多 $C(D^4+D^2)$。每一变量涉及至多 $C K D^3$ 个选中段。故新增作用的梯度分量和 Hessian 行和都至多
$$
                      C g^2\eta^{-85}\le Cg .
\tag{5}
$$
以下是[真实背景的下界](occupation.md#真实背景下的局部下界)在这些常数下的代入。原分部积分中新增一阶项只付 $Cg\sqrt m$，其中 $m=\sup_x\mathbb E_s\rho_x^2$。因 $a$ 有界，得
$$
    m\le C/g,\quad
    \sup_x\mathbb E_s\rho_x^4\le C/g^3,\quad
    \sup_l\mathbb E_s B_l^2\le C\eta^{-4}/g,\quad
    \sup_x\mathbb E_s Z_x^2\le C .
$$
第三项用了 $C_R$ 的绝对行和 $R/12$。

* 在模长的方向导数中，取半径 $D$ 的格点盒。Dirichlet 对角 Green 核与 $G_*$ 的差至多 $C D^{-1/2}$，因为前 $D$ 步尚未离开，之后仅需回返概率的尾。方向列的平方范数至多 $C D^3$，由每个元素至多 $G_*$ 即可。Hessian 误差故至多 $C g\eta^{-4}D^3\le Cg\eta^{-22}$，这里用了 (5) 及 $g^2\mathbb E_s B_l^2$。标量截断的导数损失 $O(H_0^{-2})$。因此[每分量下界 (6)](occupation.md#真实背景下的局部下界)为 $G_*-O(\eta^3)$。
* 对相位差，$\mathbb E_s\Delta^2\le C\eta^{-28}/g$，方向平方范数至多 $C R^2 D^4\le C\eta^{-28}$，$d_v\le C R D^4\le C\eta^{-26}$。Hessian 误差至多 $C g\eta^{-28}$。在需要估计导数时，截断概率和内层余弦损失至多
  $C(\eta^{-26} H_0^{-2}+g\eta^{-28})$。故[相位下界 (7)](occupation.md#真实背景下的局部下界)的加性损失至多 $C(\eta^{28}+g\eta^{-54})$。

代回段的 $V_b$，标量一项的平均占时为 $2D/3$。因此
$$
        \mathbb E_s V_b\ge F_D(z_b)-C\eta^3D
                                  \ge F_D(z_b)-\delta D .
$$
这里特意用每步误差 $\delta$，每个满段的误差为 $\delta D$，求和仍至多 $\delta l$。过密起点的 Gamma 估计只需 $g^2K$ 充分小。倾斜位移的归一和对数展开余项至多 $C g^4\eta^{-28}=o(\eta g^2 D)$。由 (4) 留出固定比例的余量后，[端点衰减 (1)](occupation.md#结论)因此可取
$$
         \exp(C g^2 D k-c\eta g^2l),\qquad
                   \tfrac12\le p_{D,g}/p_D\le2 .                  \tag{6}
$$
$k,l$ 分别为圈数和总步数。

## 长度和与横向协方差

因 $p_{D,g}\ge p_D/2$，其 Fourier 变换绝对值至多 $(1+|\widehat p_1|^D)/2\le(1+|\widehat p_1|)/2$。于是[端点估计 (5)](chain.md#用端点代替第一枚圈)可用
$$
 \begin{aligned}
      A_{n,l}&\le C[D^{3/2}(1+l)^{-3/2}+n^{-3}],\\
      B_{\infty,l}&\le C D^6 |p|^2\sqrt l .
 \end{aligned}
$$
确实独立满段数约为 $l/D$。半程鞅差及替换余项的平方至多 $C D^4 l^2 |p|^2$，再乘转移概率。若 $l<4D$，无限格闭路直接用 $l^4|p|^2$。每个相邻关系的起点数费用至多 $C(R+2+2D)^3\le C\eta^{-18}$，$C_R$ 的单项绝对值至多 $G_*$。每圈另付 $e^{C g^2D}\le2$。故[链的求和 (6)](chain.md#链的求和)中每条边只需代价 $C\eta^{-18}g^2$。

取 $\xi=c\eta g^2$ 代替长度和中的 $c g^2$，仍按每个固定 $g$ 先取体积极限。按相同的任意动量子列，上极限满足
$$
 \begin{aligned}
 U&\le C\eta^{-36}\xi^{-1/2}|p|^2,&
 V&\le C\eta^{-36}\xi^{-3/2}|p|^2,\\
 W&\le C\eta^{-9},&
 H&\le C\eta^{-9}\xi^{-1/2}.
 \end{aligned}
$$
几何级数的公比至多 $C g\eta^{-55/2}$，趋于零。于是
$$
          \limsup\Gamma_R(v)
           \le C\big(\eta^{-36}\xi^{-1/2}
              +g^2\eta^{-18-36-9}\xi^{-3/2}\big)|p|^2
           \le C\eta^{-65}g^{-1}|p|^2 .
$$
按[旋度测试的换算](chain.md#回到原磁通与反项)乘 $g^2$，取 $\eta=g^{1/120}$，则 $g\eta^{-65}=g^{11/24}$，得 (1)。最后用[中心反项的 $O((N+1)g^4)$ 余项](../diagonal/counterterm.md#共同质量反项的线性发散系数)，它是 $o(g^{2+1/120})$，故可吸收到 (2) 的右端。左端仍是[有隙参考的逐层下界](coulomb.md#正响应的阈值)。
