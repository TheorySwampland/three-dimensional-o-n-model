# 只旋转终点标量的单极粗代价

**研究推导，待复核。** 按[停止层正测度](../convex/surface.md#终点测度)取 $k,\mathsf m_k,\mathsf b_k,G_k(C)$，$a=a_k,\ g=e\sqrt a,\ \ell=-\log g,\ L=1+a^{-1}$，$X=DB/g$ 是无荷终点面。$D(x)$ 表距最近荷的格步距离加一。所有固定盒及厚度按原处方留余量。

## 结论

用[线性项的实面读数](../convex/patching.md#局部读数) $\widehat L_k(B)=(v_0,X)$，$\|v_0\|_2\le C$。则对支在所用 $Q^+$ 内的任意确定实面测试 $v$，
$$
  \boxed{\quad
     \int_{G_k(C)} e^{(v,X)}\,d\mathsf b_k
             \le \exp\big(C' L\ell^5+\tfrac12\|v-v_0\|_2^2\big) .
  \quad}                                                           \tag{1}
$$
$C'$ 与周期、停止高度、最细高度及允许的荷位置无关。与[细管角平移](../convex/strip.md)相比，$L\ell^5=O(g^{-2}\ell^5)$ 且保留了高斯二次系数。只改变标量相位，角表本身不动。本页无需[单极两面比较](../convex/upper.md)。

## 一个终点的站项

取[随机站相位](frame.md#结论) $\Omega$，令 $Z'=\bar\Omega Z$，不改 $U=e^{iB}$。按[曲率版接合密度](../convex/patching.md#局部读数)读 $\widehat S_{k,x}^{A},\widehat S_{k,x}^{0}$。键变换采用 $V\mapsto\bar\Omega_x V_{xy}\Omega_y$ 时标量乘 $\bar\Omega$ 的约定，若另取逆约定则两处同换。将证明
$$
        \sum_x\left|\mathbb E_\Omega\widehat S_{k,x}^0(Z',B)
                               -\widehat S_{k,x}^A(Z,B)\right|
                               \le C' L\ell^5 .                     \tag{2}
$$
只需在固定物理盒和半径 $R=\lceil K_0\ell\rceil$ 的格步余量上求和。$D(x)\le b_k=g^{-1/8}$ 的站用[确定磁核](../convex/magnetic.md)的指数行和及 $|Z|\le C\ell^2$，逐站代价 $O(\ell^4)$，共 $O(b_k^3\ell^4)$。

对 $D(x)>b_k$，在半径 $2R$ 立方取以 $x$ 为根的径向规范。真空势 $B^x$ 的模至多 $Cg\ell^3$，同一局部表中的标量仍记 $Z$。令 $V_k$ 在这个坐标盒中以站相位 $\omega^x$ 化成小实势 $b^x$。由[径向面和的公式](frame.md#局部小实势及一阶差)，
$$
               |b^x_e|\le C(1+d(x,e))D(x)^{-2}.
$$
记 $Z^A=\bar\omega^x Z$。则 $\widehat S^A_{k,x}$ 在 $(Z^A,B^x+b^x)$ 处读取正常行，$\widehat S^0_{k,x}$ 在 $(Z',B^x)$ 处读取同一行。两份规定的局部代表若有差异可用[同一行的规范变换](../convex/attach.md#密度与两种读法)，总尾误差 $O(g^{20})$，调大 $K_0$ 即可。

站项对常相位不变，可将 $Z'$ 再乘一共同相位使根处相对旋转为一。对站 $y$，相对相位有实提升 $\beta_y$，即从 $x$ 到 $y$ 的坐标路上 $\pm(\eta_e-b^x_e)$ 的和，符号按方向取。因 $D(y)\asymp D(x)$，由[相位的一、二阶矩 (1)](frame.md#结论)，
$$
 \begin{aligned}
       |\mathbb E_\Omega\beta_y|&\le C(1+d(x,y))^2 D(x)^{-2},\\
       \mathbb E_\Omega|\beta_y|^2
             &\le C(1+d(x,y))^4 \log(2D(x))\,D(x)^{-2} .
 \end{aligned}
$$
未要求相邻路的随机误差独立。对 $Z'-Z^A$ 用 $|e^{iv}-1-iv|\le v^2/2$，其均值受上述两个上界之和乘 $C\ell^2$ 控制，二次矩受第二上界乘 $C\ell^4$ 控制。

对[正常行 (1)](../convex/attach.md#密度与两种读法)，标量的一阶、二阶导数至多 $C\ell^2,C$，实际角的一阶导数至多 $C(1+\ell^4)$，均有到所读坐标的固定指数尾。确实从[逐站导数 (7)–(8)](../convex/action.md#局部导数与纯角项)作用于标量积分式，标量一阶导数以零标量为起点先取一次差。纯角 Maxwell 二次项已扣去。含标量的经典项每一实标量导数带一枚 $g$，三阶项乘 $Z_x$ 仍有一致界。向全环面求和后保留到 $x$ 的指数尾。以上也适用于比较的直线段。先改实角，再对标量差取含二阶积分余项的 Taylor 展开。各距离幂由指数尾支付，得到单站期望差
$$
          C\ell^4\log(2D(x))D(x)^{-2}+O(g^{26}).
$$
在各二进距离档求和即证 (2)。

## 取正积分

对每个固定 $\Omega$，相位旋转保持终点集合及参考体积，变动支撑外留足原活动积分的余量。按[终点平移 (6)](../convex/surface.md#终点角平移)取实角位移为零，
$$
      \frac{d\mathsf m_k(Z',B)}{d\mathsf m_k(Z,B)}
          =\exp\big(\widehat S_k^0(Z,B)-\widehat S_k^0(Z',B)
                                                 +O(g^{20})\big).
$$
故由 (2) 及 Jensen，
$$
    e^{\widehat S_k^0(Z,B)-\widehat S_k^A(Z,B)}
       \le e^{C L\ell^5}\,
              \mathbb E_\Omega\frac{d\mathsf m_k(Z',B)}
                                      {d\mathsf m_k(Z,B)} .
$$
在此式乘 $e^{(v-v_0,X)}d\mathsf m_k$。$X$ 不随站相位改变，逐份换元后由[实际真面上界 (1)](../convex/surface.md#终点测度)得到 (1)。整个比较保持原有锐窗、标记及表面整数。
