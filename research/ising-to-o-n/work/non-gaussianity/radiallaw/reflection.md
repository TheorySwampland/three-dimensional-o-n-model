# 三次混合词在远镜上的二阶消失

**研究推导，待复核。** 取[混合三荷](mixedthird.md#结论)的条件和 $p_r$。反射面为第一坐标 $t/2$，$U=z_0,\ P=z_{p_r}$，撇号表示按此面反射位置，另以横线表示共轭。写 $g=g_t$。内向界所用常数均统一，先取热力学及格距极限使 $c_t/c_r\to x>0$，再令 $x\downarrow0$。

## 结论

对每个 $0<\epsilon<1$，
$$
      \boxed{\quad
       \limsup_r\frac{\|U^2P\|_{\rm refl}^2}{c_r^2 g^3}
                               \le C_\epsilon x^{5-\epsilon} .
          \quad}                                                     \tag{1}
$$
特别是反射范数在 $c_r x^2 g^{3/2}$ 单位趋零。这里并未在 $c_t/c_r$ 本身趋零的单列上获得相对误差。

## 一张缩窗与普通真点的配对

置 $P$ 所在母窗质量一。以 $V$ 表 $t$ 级光滑概率窗的 $z$ 磁腿，**不除** $\sqrt g$，其支撑在正卦限、第一坐标小于 $1/3$，中心势 $(G*v)(0)=1$ 可另以正常数调整。令 $W'$ 为以反射点 $t e_1$ 为中心、支在 $t/10$ 球内的光滑径向概率窗，同样以未除磁单位的 $z$ 腿记。则固定 $x>0$ 时，
$$
 \begin{aligned}
     \| (U')^2-c_t (W')^2\|_{\rm refl}&=o(c_t g),\\
     \| U'P'-x (W')^2\|_{\rm refl}&=o(xg).
 \end{aligned}                                                       \tag{2}
$$
第一行见[真二荷的径向替换](point.md#在外尺度换成径向球平均)。第二行先把 $U'$ 改成宽度 $\delta r$ 的光滑概率窗，固定 $\delta>0$。将整份 $U'P'$ 按该窗同步平移，反射范数代价 $O_\delta(rg/t)$，由[空带微分](../../continuity/prediction.md#跨空带的微分)及同号普通腿跨面的 $O(g)$ 反射范数即可。再把 $P'$ 平移回去，按共同光滑包络付 $O(\delta g)$。固定 $\delta$ 时，对两份平滑概率窗和它们的平均使用[正比时的镜面强收敛 (1)](align.md#结论)，以极化得到其乘积和 $x (W')^2$ 的预测差为 $o(g)$。确实两项的预测都由同一 Poisson 磁预测平方乘 $x$ 逼近，$W'$ 的投影可直接用球平均及磁 Wick 配对。先送格距再送 $\delta\to0$，即得第二行。

还要用
$$
                    \| U^2P\bar V\|_{\rm refl}
                                     \lesssim c_r g^2 .              \tag{3}
$$
在反射平方中沿第二坐标分开 $V$ 的两份与原镜面下两个小盒，沿相应间隙再作反射 Cauchy。普通腿一侧范数为 $O(g)$，高荷侧由[相离四盒](side.md#有限多个相离内盒)给 $O(c_r^2 g^3)$，因为每盒净荷为三，代价 $O(b_r\sqrt{g_r}(g/g_r)^{3/2})$。这就证明 (3)。

## 四个自由标签

记 $C(A)$ 是平面词 $A$ 的期望。用公共背景 $U^2\bar U'$，可选标签 $P,\bar U',\bar P',\bar V$。由[四标签三角](../../large-charge/labelexchange.md#三角不等式)，
$$
 \begin{aligned}
  C(U^2\bar U'\bar V)\|U^2 P\|_{\rm refl}^2
       \le {}& 2 C(U^2\bar U'^2) C(U^2P\bar U'\bar P'\bar V)\\
             &+2 C(U^2\bar U'\bar P') C(U^2P\bar U'^2\bar V).
 \end{aligned}                                                       \tag{4}
$$
左边首项 $\asymp c_t g^2$ 由分离磁链，右边两行首项分别为 $O(c_t^2 g^2)$、$O(x c_t g^2)$，后者用 (2)。两行末项按 (2)–(3) 分别为
$$
 \begin{aligned}
                 & x C(U^2P\overline{W'}^{\,2}\bar V)
                                      +o(c_r x g^3),\\
                 & c_t C(U^2P\overline{W'}^{\,2}\bar V)
                                      +o(c_r c_t g^3).
 \end{aligned}
$$
$\bar V$ 与 $\overline{W'}$ 同为 $t$ 级普通母窗，支在离开原点的同一固定环带。用和窗的立方作正上界，再用[三次混合系数 (1)](mixedthird.md#结论)，得到
$$
          \limsup_r
             \frac{C(U^2P\overline{W'}^{\,2}\bar V)}
                        {c_r g^3}
                         \lesssim_\epsilon x^{3-\epsilon}.
$$
代回 (4) 即得 (1)。
