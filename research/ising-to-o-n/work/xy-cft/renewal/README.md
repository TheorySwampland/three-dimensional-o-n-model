# 以多层报告壳排除秩一穿越

**研究推导，待复核。** 三维临界零场自由 XY。这里把[原有区间](../trial/rank.md)缩为单个底能三。以 $K$ 表聚点集，$r_P$ 为内部及立方不变的磁三次重数。若全格距选择失败，则 $K$ 的每一点都有 $r_P\ge2$ 或存在非磁三次正底。实际访问与不动参照都按同一份格胞的方差约定。

| 编号 | 结论 | 直接上游及用途 |
|---|---|---|
| N1 | [对数窗口和小参照事件的壁范数](window.md) | [实际传递的幂](../trial/rate.md)、[局部费用](../trial/weight.md)。所需 $\alpha>3$ 可以任意接近三 |
| N2 | [近处没有足够费用的真实概率](stop.md)，平方根也能由下一步壁范数支付 | N1、[多壳替换](../equator/detector.md)、[两处余项传递](../equator/remainder.md)。按小间隔连续扩大检查半径 |
| N3 | **[近区向细层收缩](step.md)**，只对同一类事件取上确界，付一次空间体积 | N2、[自由盒多壳替换](../equator/detector.md)、[有外乘子的一阶比较](../equator/remainder.md#一枚外部乘子) |
| N4 | [对数盒测试的相对误差](peak.md) | N3、[未假设实际完备时的固定侧](../extended/exterior.md)。只需充分长的对数窗口 |
| N5 | **[一个聚点磁三次秩至多一且无非磁三次正底即有唯一性](rank.md)** | N4、[秩一选择](../analytic/selection.md)、[固定参照](../rarity/lift.md)、[稀有事件峰](../rarity/peak.md) |

另一路[整对镜像的归纳](../extended/reflection.md)直接用真实全格中的反射平方作小概率事件，得[同一判据](../extended/simple.md)。两路共用[原格平滑与整表比较](../trial/README.md)。
