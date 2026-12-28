# 均匀各向异性对远处二点的线性响应

**研究推导，待复核。** 采用[常数定标](unit.md)的 W 和上游结果。$X=J,F_{12}$ 分别取原来的 $A=A_D,A_F$，$q=2\Delta$。$G(u)=E[s_0\cdot s_u]$。在三维零场最近邻自由 XY 的 $\beta_\chi$，对 $u\ne0$ 记
$$
   K_X(u)=\frac1{G(u)}\sum_{x\in\mathbb Z^3}
                                      E[X(x)\,s_0\cdot s_u].
$$
则每个固定 $u$ 的和绝对收敛，并有**逐方向**的一致渐近式
$$
   \boxed{\qquad K_X(u)=q L_X\,\widehat u^t A\widehat u+o(1)
                               \qquad (|u|\to\infty).\qquad}         \tag{1}
$$
若 $L_X=0$，则 $K_X(u)=O(|u|^{-\eta_0})$，某个 $\eta_0>0$。特别地
$$
     K_J(n e_1)\to 2\Delta L_J,\qquad
     K_{F_{12}}(n(e_1+e_2))\to\Delta L_{F_{12}}.                     \tag{2}
$$

精确的微分约定为在原全格态里对有限扰动 $\exp(t\sum_{x\in Q_m}X(x))$ 归一化，求 $G(u)$ 的对数在零处的导数，再送 $m\to\infty$。也可在固定 $m$ 下先取有限自由图并送热力学极限。没有用任一非零 $t$ 时整格改变的模型可微或临界曲面光滑。

## 两个截断估计

记 $m_s$ 为[自由壁一阶预测](../xy-cft/stress/gate.md)。以下是[小洞截断](../xy-cft/stress/trim.md#只保留原先两个固定模板检验)与[任意块的反射幂](../ward/parity.md#三类块)的直接合用。设 $Z$ 支在 $Q_s$，$H$ 支在另一中心的 $Q_h$，两中心最大范数距离为 $D\gg s+h$。可取 $s,h$ 大于固定起点，约定
$$
         E Z=0,\quad m_s(Z)\le M,\qquad m_h(H)\le N .
$$
若 $Z$ 在立方群平均下为零，可固定 $\Delta<\sigma<1$，有
$$
             |E[Z H]|\le C MN (s/D)^\sigma.                        \tag{3}
$$
一般中心化 $Z$ 有同一估计，指数可用 $1/2$。

证明时取充分大的固定整数 $b$，$s_j=b^j s$。从 $Z_0=Z$ 逐层截出支在 $Q_{s_{j+1}}$ 的 $B_{j+1}$，余下 $Z_{j+1}=Z_j-B_{j+1}$，满足
$$
  \|B_{j+1}\|_\infty\le C M b^{-j\sigma},\qquad
                    m_{s_{j+1}}(Z_{j+1})\le M b^{-(j+1)\sigma}.
$$
在 (3) 中先把 $Z$ 分为有限个镜奇部分。具体用关于立方群平均的差，再按[反射生成](../ward/parity.md#一次奇性与有界谱)分解，每份的预测费用至多固定倍。对镜奇部分逐个截断，保持镜奇。取 $k$ 使 $s_k\le c D<s_{k+1}$，$c$ 充分小。余项与 $H$ 的协方差用[两盒切口](../xy-cft/stress/fixed.md#用一阶预测控制全分离核)，至多 $C MN b^{-k\sigma}$。两个均值的乘积亦有同界。

对截出的每一份，用最大坐标间隙内的镜面作反射 Cauchy–Schwarz，两读数均先减均值。$H$ 的镜像平方按两盒切口至多 $C N^2$。$B_{j+1}$ 的镜像平方用任意块的反射幂 (1)，开方后得
$$
                C M b^{-j\sigma}(s_{j+1}/D)^\gamma,\qquad
       \gamma=3/2\ \text{于镜奇部分},\qquad
       \gamma=1/2\ \text{于一般部分}.
$$
对两个 $\gamma$ 分别求几何和，即得结论。原式是协方差，因而在一般中心化情形无需各步保持截后均值为零。

## 两个近端和外尾

写 $R=\lceil|u|\rceil$，$z_l$ 是实分量磁单位。对 $1\le r\ll R$，以 $0$ 为心取立方群不变的壳 $r\le|x|<2r$，置
$$
                 Z_r=s_0^i\sum_{x\ \mathrm{在壳内}}X(x).
$$
对相同半径的任意立方群不变子壳亦可。由 $m_l(X)\le C l^{-3}$ 及磁点预测 $m_l(s^i)\le C/z_l$，
$$
                          m_{C_1 r}(Z_r)\le C/z_r .                 \tag{4}
$$
确实对每个 $x$ 先在两个半径 $c r$ 的内盒预测，再在大自由盒切开这两盒，外壁测试模至多一。每项至多 $C r^{-3}/z_r$。底部固定有界半径及 $x=0$ 直接用局部有界性。$Z_r$ 仍按 $X$ 的立方型变化。用 $H=s_u^i$，取 $h\asymp R$ 充分小，在 (3) 中除以 $G(u)\asymp z_R^{-2}$。任取 $\Delta<\Delta'<\sigma$，按[正则变化](../xy-cft/normalization.md)得
$$
    \left|\sum_{x\ \mathrm{在壳内}}\frac{E[X(x)\,s_0\cdot s_u]}{G(u)}\right|
               \le C\frac{z_R}{z_r}(r/R)^\sigma
               \le C (r/R)^{\sigma-\Delta'} .                     \tag{5}
$$
另一端同理。这里对近端按壳合并，未把绝对值分到各项。

在 $|x|\gg R$ 取 $Z=s_0\cdot s_u-G(u)$。同一两盒估计给 $m_{C_1R}(Z)\le C G(u)$。取 $H=X(x)$，$h\asymp |x|$ 充分小，用一般版本得
$$
   \frac{|E[X(x)\,s_0\cdot s_u]|}{G(u)}
                  \le C |x|^{-3}(R/|x|)^{1/2}.                    \tag{6}
$$
这也给出固定 $u$ 的绝对收敛。若 $L_X=0$，由[严格余幂](unit.md#对相对误差求和)可在 (4)、(5) 右边补 $r^{-\eta}$，在 (6) 右边补 $|x|^{-\eta}$，中段三只互离盒直接给总费用 $O(R^{-\eta})$。按二幂相加即可取 $0<\eta_0<\min(\eta,\sigma-\Delta')$。

## 线性速度

沿任意 $u/R\to d$，$|d|=1$，以 $1/R$ 为格距。先避开两点的小球及无穷远，再在 (5)、(6) 的控制下去掉截断，由分离核收敛得
$$
         -L_X\,\mathrm{pv}\int_{\mathbb R^3}
       \frac{\langle T(A,y)\Phi^1(0)\Phi^1(d)\rangle}
                                   {\langle\Phi^1(0)\Phi^1(d)\rangle}\,dy .
$$
近端用同心球删。标准三点的 $|y|^{-3}$ 齐次主项为无迹二次球谐，球均值为零，余项 $O(|y|^{-2})$。另一端相同。无穷远核 $O(|y|^{-6})$。故这是[标准接触延拓](../xy-cft/stress/diagonal.md#接触延拓)中相同的积分，也可先以两点附近互离的磁窗取平均，再缩窗。用[标准 Ward 式 (8)](../xy-cft/stress/diagonal.md#非零性与-ward)，在大球内取 $v(y)=Ay$，球外按半径同比例光滑截断。截断带的应变一致有界，积分消失。两点处 $\operatorname{div}v=0$，所剩右端为
$$
          -L_X\,(Ad)\cdot\nabla_d\log |d|^{-q}=q L_X d^t A d .
$$
方向球紧给 (1) 的一致性。

## 方向二阶矩

取非零、非负、光滑紧支的径向权 $\chi$。由 (1)，
$$
 \lim_{R\to\infty}
   \frac{\sum_{u\ne0} \chi(u/R)(u^t A u)\,G(u)K_X(u)}
        {\sum_{u\ne0} \chi(u/R)|u|^2G(u)}
                  =\frac{2q}{15}(A:A)L_X .                          \tag{7}
$$
归一化的二点 Riemann 和给相同的径向因子，方向平均用
$\int_{\mathbb S^2}(d^t A d)^2\,d\omega(d)=2(A:A)/15$，$d\omega$ 为球上概率。原点无原子且 $K_X$ 一致有界。分子是**全格均匀耦合方向**在原磁二阶矩上的导数，取上述有限扰动、先导数后耗尽的顺序。$D$ 型增第一轴最近邻并等量减第二轴，$F$ 型增 $e_1+e_2$ 的面对角键并等量减 $e_1-e_2$ 的键。具体可把每枚 $X$ 换成两条有向起点键之差再在 $x$ 求和。改变的是有限个平移后的边界层，层上每项对固定 $u$ 为 $O_u(|x|^{-4\sigma_0})$，$2\sigma_0>1$，由[两组跨边配对](../os/cluster.md)及[磁二点严格幂](../large-charge/magneticpower.md)，故差趋零。对新对角边只问在零处的导数。未由 (7) 推出该方向的严格正下界。
