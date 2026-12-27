# 大窗根表对内窗根表的逐阈值限制

**研究推导，待复核。** 在[可见磁根](square.md#结论)的三维最近邻零场球面、偶周期磁化率端点的周期极限、固定有限 $N\ge3$、W 和宽二荷纪录上，下面不要求大窗倒根平方可和。关键是把两荷源之一先固定成非负方向，对另一份作行列式。由[报告的凸管](hull.md#凸管)，极限中矩阵的次序只需磁势上界。

## 结论

在闭盒 $D$ 的主窗单位上，取 $a=\mathbf1$，$b\ge0$ 连续，支撑在给定的内紧集，
$$
                     \|G b\|_\infty\le1,\qquad q=\int b .
$$
对非负窗 $f$，由 $\Phi(z f e_0)$ 的正根 $\lambda$ 形成降序表
$$
                  \gamma_j(f)=2/\lambda_j^2 ,
$$
按重数计，不足补零。于是 $\sum\gamma_j(f)^2=2V(f e_0)$ 是[可见四次和](visible.md#结论)的两倍，$\sum\gamma_j(f)=H(f e_0)$。下文记 $\gamma_j=\gamma_j(a)$，常数可依赖盒及所给内紧集。

存在 $C\ge1$，对任意非负递增凸函数 $\varphi$，$\varphi(0)=0$，
$$
 \boxed{\qquad
   \sum_j\varphi(\gamma_j(b)/C)
                 \le C q\sum_j\varphi(\gamma_j).
          \qquad}                                                   \tag{1}
$$
特别可以逐阈值取 $\varphi(s)=(s-t)_+$，给出每个门槛上方的超额总和。对每个 $1<p\le2$ 还有
$$
 \boxed{\qquad
    \|\gamma(b)\|_p\lesssim
       q\sum_{\gamma_j>t}\gamma_j
              +\left(q\sum_{\gamma_j\le t}\gamma_j^p\right)^{1/p}
                                     \qquad(t>0) .
          \qquad}                                                   \tag{2}
$$
最近根满足 $\gamma_1(b)\lesssim q\sum_{\gamma_j>t}\gamma_j+t$。从而
$$
    \boxed{\qquad
        \sum_j\gamma_j^p<\infty,\quad 1\le p\le2
          \quad\Longrightarrow\quad
         V(b e_0)=o(q^{2/p})\qquad(q\downarrow0).
        \qquad}                                                     \tag{3}
$$
$p>1$ 时，先固定 $t$ 再送 $t\downarrow0$，(2) 给
$\|\gamma(b)\|_p=o(q^{1/p})$。$p=1$ 时要另用[二次和](square.md#结论)的根群位移。特别仅用总有的 $\sum_j\gamma_j^2<\infty$ 下，(3) 给可见四次和 $o(q)$。与[完整四次式](four.md#一条光滑大窗)的 $O(q)$ 相比，此处获得了严格消失，但只涉及可见部分。

例如，若可见四次和在一列内窗上 $\gtrsim q^\alpha$，其中 $1\le\alpha\le2$，则大窗上 $\sum_{\lambda>0}\lambda^{-4/\alpha}$ 必发散。当大窗有 $\gamma_j\le C_0/j$ 时，用 $p=2,t=q$ 在 (2) 得 $V(b e_0)\lesssim q^2\log^2(2/q)$。

## 使用两荷源的一个平面

写
$$
       \Psi(p,h)=\Phi\big((p+h)/\sqrt2,(p-h)/\sqrt2,0,\ldots,0\big).
$$
这使用 $Z=(Y^0+\mathrm iY^1)/\sqrt2$，因为实际线性项正是 $-\mathrm i(Z_p+\bar Z_h)$ 乘极点单位。配平给 $\Psi(zp,zh)=\Psi(z^2p,h)$，并可交换 $p,h$。当两窗非负时，$\Psi(t p,h)$ 的根均在正实轴，用 $\gamma_j(p,h)$ 记其模倒数。上节的 $\gamma_j(f)$ 恰为 $\gamma_j(f,f)$。

固定 $h\ge0$。在第一荷源只用 $a,b$ 两方向，则有同一序列空间上的非负对角紧算子 $\Gamma$ 与有界自伴 $B$，使
$$
 \begin{gathered}
         \Gamma_{jj}=\gamma_j(a,h),\qquad 0\preceq B\preceq C I,\\
         T(x,y)=\Gamma^{1/2}(xI+yB)\Gamma^{1/2}.                  \tag{4}
 \end{gathered}
$$
对任意实 $x,y$，$T(x,y)$ 的非零特征值就是 $\Psi(t(xa+yb),h)$ 全部非零根的**带号倒数**。$C$ 不依赖 $b,h$，矩阵本身可以依赖两者。只需在 $\Gamma$ 的非零空间取 $B$。

先用依赖 $b$ 的上界。取 $L>\|b\|_\infty$，在格点逼近中以 $b,La-b$ 两个非负方向作[两荷源实稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)。固定一组正源，用[两个方向的行列式](../axispair/spike.md#由同轴恢复两轴)并将余下源的符号改成这里的相位。在 $x a+y b$ 上得到
$$
                \det(I-x\Gamma_n-y T_n),\qquad
                     0\preceq T_n\preceq L\Gamma_n .
$$
另有去二次项用的指数，关于 $x,y$ 至多一次的对数，不影响零集。这里允许 $b,h$ 有零点，由该稳定逼近的实特化或非负窗极限得到。对角化 $\Gamma_n$，取 $T_n=\Gamma_n^{1/2}B_n\Gamma_n^{1/2}$，$0\preceq B_n\preceq L I$。

$\operatorname{tr}\Gamma_n^2$ 一致有界，因为它是负的二阶对数导数，极限由两对四阶型给出。将对角元降序排列，补零，取对角元逐项收敛、$B_n$ 弱算子收敛的子列。由紧集收敛及 Hurwitz，极限对角元正是 $\gamma_j(a,h)$。$\Gamma_n^{1/2}$ 在算子范数一致可截尾，故
$$
          x\Gamma_n+y T_n\longrightarrow T(x,y)
$$
在算子范数收敛。由紧自伴谱的收敛及相同的根计数得 (4) 所述的带号表。这个步骤没有把可能留在无穷远的平方和算进谱中。

## 把矩阵上界从一致范数换成磁势

记 $u(p,h)$ 为 $\Psi$ 定义中传给 $\Phi$ 的实色列。对某一固定 $c\ge1$，
$$
                      u(ca-b,h)\in\overline{\mathscr H}.             \tag{5}
$$
事实上由[内支窗的一根腿 (3)](slot.md#一根有号腿的次序)，$(ca-b)e_0\in\overline{\mathscr H}$。在零、一两根色轴上作保持未来锥的常数 Lorentz 变换，这个闭凸锥不变。可直接用[逐点判别](../frame/dual.md#不用选报告的判别式)，每个报告的严格方向在盒界附近严格未来，$G$ 逐色作用且与常数变换交换，逐点 Lorentz 内积也保持。变换后再取凸包与闭包即可。故将两荷坐标分别乘以 $t,t^{-1}$ 再整体除以 $t$，送 $t\to\infty$ 得 $u(ca-b,0)\in\overline{\mathscr H}$。加上原闭锥中的 $u(0,h)$ 就是 (5)。

因此 $\Psi(z(ca-b),zh)$ 关于 $z$ 只有实根，先用开锥方向再以原点值为一取极限。由配平，$\Psi(t(ca-b),h)$ 关于 $t$ 的根全正。代入 (4) 知 $T(c,-1)\succeq0$，即 $B\preceq c I$。这一步利用了先固定一组非负源，故常数方向 $a$ 给出的 $\Gamma$ 本身是非负的。

## 逐个压缩和空间平均

由 (4) 先固定 $h=b$，再用交换对称性，得
$$
         \gamma_i(b,b)\le c\,\gamma_i(a,b)=c\,\gamma_i(b,a).
                                                                    \tag{6}
$$
下用 (4) 在 $h=a$ 的表示，$\Gamma_{jj}=\gamma_j$。记 $E=B/c$，则 $0\preceq E\preceq I$，$\gamma_i(b,a)/c$ 是 $E^{1/2}\Gamma E^{1/2}$ 的降序谱。于是
$$
  \sum_i\varphi(\gamma_i(b,b)/c^2)
             \le\sum_j E_{jj}\varphi(\gamma_j).
                                                                    \tag{7}
$$
只须在左边每个非零特征值的单位特征向量 $v_i$ 上以
$|\langle e_j,E^{1/2}v_i\rangle|^2$ 为权，补零点质量到一，应用标量 Jensen 后求和。

对 $\Gamma$ 每组相同的正特征值 $\gamma$，对应对角项的和有不依赖矩阵选择的表达，
$$
      c\sum_{j:\gamma_j=\gamma} E_{jj}
       =\operatorname*{Res}_{x=1/\gamma}
              \left.\partial_y\log\Psi(xa+y b,a)\right|_{y=0}.
                                                                    \tag{8}
$$
在有限行列式中逐项求导即得；过极限时用只包这群根的小圆，有限块的对角项收敛，根簇总重数不变。右侧为 $b$ 的正线性泛函，且在 $a$ 上的值正好是重数。这些性质也可用实稳定相邻商直接得到。

在一个固定小球内平移 $b$，保持内支。$G b$ 的上界可仍取一，因正径向递减差核与内支条件，其全空间势的上确界在包含支撑的闭盒取得。$\gamma_i(b,b)$ 不随平移改变。由 (8)，对角项分组后的平均至多 $C q$ 乘该组重数，因为 $b$ 的平移平均逐点不超过 $C q a$。在 (7) 分组取平均，得 (1)。

## 对低次序的根只用一次迹

将 $E^{1/2}\Gamma E^{1/2}$ 按 $\Gamma$ 大于 $t$ 或不超过 $t$ 的两块写成非负算子的和。第一块用迹上界其 $p$ 范数，第二块按 (7) 的 Jensen 步骤给
$$
   \|\gamma(b)\|_p\le c^2\left[
      \sum_{\gamma_j>t}\gamma_j E_{jj}+
        \left(\sum_{\gamma_j\le t}\gamma_j^p E_{jj}\right)^{1/p}
                         \right].
$$
右端两次分组平均，第二份再用凹性，即为 (2)。若只看最近的根，第二块算子范数直接不超过 $t$。这也说明估计不要求给不同平移选择可测的共同矩阵表，平均的始终是 (8) 中的线性泛函。
